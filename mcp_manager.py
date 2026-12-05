"""Минимальный MCP-клиент (JSON-RPC over stdio) + конфиг серверов.

Только stdlib. Поддерживает жизненный цикл:
- load/save конфига: список серверов {name, command, args, env, enabled}
- connect(name): spawn subprocess, initialize, notifications/initialized, tools/list
- call_tool(server, tool_name, arguments) -> str
- disconnect(name) / disconnect_all()

Протокол: каждая JSON-RPC строка с Content-Length? Нет — MCP stdio
использует построчные JSON (newline-delimited). Так работают
официальные Python/Node SDK в stdio-режиме.
"""

from __future__ import annotations

import json
import os
import queue
import subprocess
import sys
import threading
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


MCP_CONFIG_FILENAME = "mcp_servers.json"


def get_mcp_config_path(config_dir: str) -> str:
    return os.path.join(config_dir, MCP_CONFIG_FILENAME)


def load_mcp_servers(config_dir: str) -> List[Dict[str, Any]]:
    path = get_mcp_config_path(config_dir)
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict) and isinstance(data.get("servers"), list):
            return [s for s in data["servers"] if isinstance(s, dict)]
        if isinstance(data, list):
            return [s for s in data if isinstance(s, dict)]
    except (OSError, json.JSONDecodeError):
        pass
    return []


def save_mcp_servers(config_dir: str, servers: List[Dict[str, Any]]) -> None:
    path = get_mcp_config_path(config_dir)
    os.makedirs(config_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"servers": servers}, f, ensure_ascii=False, indent=2)


def default_server_entry(name: str = "my-server") -> Dict[str, Any]:
    if sys.platform == "win32":
        return {"name": name, "command": "python", "args": ["-m", "my_mcp_server"], "env": {}, "enabled": True}
    return {"name": name, "command": "python3", "args": ["-m", "my_mcp_server"], "env": {}, "enabled": True}


class MCPConnectionError(RuntimeError):
    pass


class _StdioConn:
    """Живое stdio-соединение с MCP-сервером."""

    def __init__(self, proc: subprocess.Popen, name: str):
        self.proc = proc
        self.name = name
        self._id = 0
        self._lock = threading.Lock()
        self._pending: Dict[Any, queue.Queue] = {}
        self._pending_lock = threading.Lock()
        self._reader = threading.Thread(target=self._read_loop, daemon=True)
        self._closed = False
        self._reader.start()

    def _next_id(self) -> int:
        with self._lock:
            self._id += 1
            return self._id

    def _read_loop(self):
        assert self.proc.stdout is not None
        while True:
            line = self.proc.stdout.readline()
            if not line:
                break
            line = line.strip()
            if not line:
                continue
            try:
                msg = json.loads(line.decode("utf-8", errors="replace"))
            except (json.JSONDecodeError, UnicodeDecodeError):
                continue
            msg_id = msg.get("id")
            if msg_id is not None:
                with self._pending_lock:
                    q = self._pending.get(msg_id)
                if q is not None:
                    q.put(msg)
            # notifications от сервера игнорируем

    def request(self, method: str, params: Optional[Dict[str, Any]] = None, timeout: int = 20) -> Dict[str, Any]:
        if self._closed:
            raise MCPConnectionError(f"MCP '{self.name}': соединение закрыто")
        req_id = self._next_id()
        payload = {"jsonrpc": "2.0", "id": req_id, "method": method}
        if params is not None:
            payload["params"] = params
        q: queue.Queue = queue.Queue()
        with self._pending_lock:
            self._pending[req_id] = q
        try:
            assert self.proc.stdin is not None
            self.proc.stdin.write((json.dumps(payload) + "\n").encode("utf-8"))
            self.proc.stdin.flush()
        except (OSError, ValueError) as exc:
            with self._pending_lock:
                self._pending.pop(req_id, None)
            raise MCPConnectionError(f"MCP '{self.name}': ошибка записи: {exc}")
        try:
            resp = q.get(timeout=timeout)
        except queue.Empty:
            with self._pending_lock:
                self._pending.pop(req_id, None)
            raise MCPConnectionError(f"MCP '{self.name}': таймаут метода {method}")
        finally:
            with self._pending_lock:
                self._pending.pop(req_id, None)
        if "error" in resp and resp["error"]:
            raise MCPConnectionError(f"MCP '{self.name}': {resp['error']}")
        return resp.get("result") or {}

    def notify(self, method: str, params: Optional[Dict[str, Any]] = None) -> None:
        try:
            assert self.proc.stdin is not None
            payload = {"jsonrpc": "2.0", "method": method}
            if params is not None:
                payload["params"] = params
            self.proc.stdin.write((json.dumps(payload) + "\n").encode("utf-8"))
            self.proc.stdin.flush()
        except (OSError, ValueError):
            pass

    def close(self):
        self._closed = True
        try:
            if self.proc.stdin:
                self.proc.stdin.close()
        except (OSError, ValueError):
            pass
        try:
            self.proc.terminate()
        except (OSError, ProcessLookupError):
            pass


@dataclass
class MCPTool:
    server: str
    name: str
    description: str = ""
    input_schema: Dict[str, Any] = field(default_factory=dict)

    @property
    def qualified_name(self) -> str:
        return f"{self.server}__{self.name}"

    def to_openai_tool(self) -> Dict[str, Any]:
        schema = self.input_schema if isinstance(self.input_schema, dict) else {}
        if schema.get("type") != "object":
            schema = {"type": "object", "properties": schema.get("properties", {} ) if isinstance(schema, dict) else {}}
        return {
            "type": "function",
            "function": {
                "name": self.qualified_name,
                "description": f"[MCP:{self.server}] {self.description or self.name}"[:1024],
                "parameters": schema or {"type": "object", "properties": {}},
            },
        }


class MCPManager:
    """Управляет несколькими MCP-серверами."""

    def __init__(self):
        self._conns: Dict[str, _StdioConn] = {}
        self._tools_cache: Dict[str, List[MCPTool]] = {}
        self._lock = threading.Lock()

    # -- lifecycle --
    def is_connected(self, name: str) -> bool:
        with self._lock:
            conn = self._conns.get(name)
        return conn is not None and conn.proc.poll() is None

    def connected_names(self) -> List[str]:
        with self._lock:
            return [n for n, c in self._conns.items() if c.proc.poll() is None]

    def connect(self, entry: Dict[str, Any], timeout: int = 20) -> List[MCPTool]:
        name = str(entry.get("name") or "").strip()
        command = str(entry.get("command") or "").strip()
        if not name:
            raise MCPConnectionError("Пустое имя MCP-сервера")
        if not command:
            raise MCPConnectionError(f"MCP '{name}': пустая команда запуска")
        args = entry.get("args") or []
        if isinstance(args, str):
            args = args.split()
        args = [str(a) for a in args]
        extra_env = entry.get("env") or {}
        env = dict(os.environ)
        if isinstance(extra_env, dict):
            for k, v in extra_env.items():
                env[str(k)] = str(v)

        self.disconnect(name)
        try:
            if sys.platform == "win32":
                si = subprocess.STARTUPINFO()
                si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                si.wShowWindow = subprocess.SW_HIDE
            else:
                si = None
            proc = subprocess.Popen(
                [command] + args,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                env=env,
                startupinfo=si,
                bufsize=1,
            )
        except (OSError, ValueError) as exc:
            raise MCPConnectionError(f"MCP '{name}': не удалось запустить: {exc}")

        conn = _StdioConn(proc, name)
        try:
            conn.request("initialize", {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "clientInfo": {"name": "llm-server-controller", "version": "0.2.1"},
            }, timeout=timeout)
            conn.notify("notifications/initialized", {})
            result = conn.request("tools/list", {}, timeout=timeout)
        except Exception as exc:
            conn.close()
            raise MCPConnectionError(f"MCP '{name}': handshake failed: {exc}")

        tools: List[MCPTool] = []
        for t in result.get("tools") or []:
            if not isinstance(t, dict):
                continue
            tools.append(MCPTool(
                server=name,
                name=str(t.get("name") or ""),
                description=str(t.get("description") or ""),
                input_schema=t.get("inputSchema") or {},
            ))
        tools = [t for t in tools if t.name]
        with self._lock:
            self._conns[name] = conn
            self._tools_cache[name] = tools
        return tools

    def disconnect(self, name: str) -> None:
        with self._lock:
            conn = self._conns.pop(name, None)
            self._tools_cache.pop(name, None)
        if conn is not None:
            conn.close()

    def disconnect_all(self) -> None:
        with self._lock:
            conns = list(self._conns.values())
            self._conns.clear()
            self._tools_cache.clear()
        for c in conns:
            c.close()

    def tools(self, name: str) -> List[MCPTool]:
        with self._lock:
            return list(self._tools_cache.get(name, []))

    def all_tools(self) -> List[MCPTool]:
        with self._lock:
            out: List[MCPTool] = []
            for lst in self._tools_cache.values():
                out.extend(lst)
            return out

    def call_tool(self, server: str, tool: str, arguments: Dict[str, Any], timeout: int = 60) -> str:
        with self._lock:
            conn = self._conns.get(server)
        if conn is None or conn.proc.poll() is not None:
            raise MCPConnectionError(f"MCP '{server}': нет подключения")
        result = conn.request("tools/call", {"name": tool, "arguments": arguments or {}}, timeout=timeout)
        parts: List[str] = []
        for item in result.get("content") or []:
            if not isinstance(item, dict):
                continue
            if item.get("type") == "text" and item.get("text"):
                parts.append(str(item["text"]))
            elif "data" in item:
                parts.append(f"[blob {item.get('mimeType', '')}]")
        if parts:
            return "\n".join(parts)
        return json.dumps(result, ensure_ascii=False)[:4000]
