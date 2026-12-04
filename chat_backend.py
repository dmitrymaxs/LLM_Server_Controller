"""OpenAI-совместимый клиент для llama-server (только stdlib).

Используется правой панелью чата. Поддерживает:
- GET /v1/models (проверка доступности)
- POST /v1/chat/completions (обычный + streaming SSE)
- OpenAI tools (function calling) для агентского режима
"""

from __future__ import annotations

import json
import urllib.request
import urllib.error
import threading
import time
from typing import Any, Callable, Dict, List, Optional


def _base_url(server_url: str) -> str:
    url = (server_url or "").strip().rstrip("/")
    if not url:
        return ""
    # llama-server отдаёт WebUI на /, а API на /v1/*
    return url


def _headers(api_key: str = "") -> Dict[str, str]:
    h = {"Content-Type": "application/json"}
    if api_key:
        h["Authorization"] = f"Bearer {api_key}"
    return h


def check_connection(server_url: str, api_key: str = "", timeout: int = 5) -> bool:
    """True если сервер отвечает на /v1/models."""
    base = _base_url(server_url)
    if not base:
        return False
    try:
        req = urllib.request.Request(
            f"{base}/v1/models", headers=_headers(api_key), method="GET"
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return 200 <= resp.status < 300
    except Exception:
        return False


def chat_completion(
    server_url: str,
    messages: List[Dict[str, Any]],
    temperature: float = 0.7,
    max_tokens: int = 2048,
    api_key: str = "",
    tools: Optional[List[Dict[str, Any]]] = None,
    timeout: int = 300,
) -> Dict[str, Any]:
    """Нестриминговый запрос. Возвращает dict message (OpenAI формат)."""
    base = _base_url(server_url)
    payload: Dict[str, Any] = {
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": False,
    }
    if tools:
        payload["tools"] = tools
        payload["tool_choice"] = "auto"
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        f"{base}/v1/chat/completions", data=data, headers=_headers(api_key), method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace") if hasattr(exc, "read") else ""
        raise RuntimeError(f"HTTP {exc.code}: {body[:500]}")
    obj = json.loads(raw)
    choices = obj.get("choices") or []
    if not choices:
        raise RuntimeError(f"Пустой ответ сервера: {raw[:500]}")
    return choices[0].get("message") or {}


def chat_completion_stream(
    server_url: str,
    messages: List[Dict[str, Any]],
    on_token: Callable[[str], None],
    temperature: float = 0.7,
    max_tokens: int = 2048,
    api_key: str = "",
    tools: Optional[List[Dict[str, Any]]] = None,
    timeout: int = 300,
    on_tool_calls: Optional[Callable[[List[Dict[str, Any]]], None]] = None,
    stop_event: Optional[threading.Event] = None,
) -> Dict[str, Any]:
    """Стриминговый запрос (SSE). on_token вызывается для каждого чанка.

    Возвращает финальный message dict (включая tool_calls если были).
    """
    base = _base_url(server_url)
    payload: Dict[str, Any] = {
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": True,
        "stream_options": {"include_usage": True},
        "timings_per_token": True,
    }
    if tools:
        payload["tools"] = tools
        payload["tool_choice"] = "auto"
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        f"{base}/v1/chat/completions", data=data, headers=_headers(api_key), method="POST"
    )
    full_text: List[str] = []
    tool_calls_acc: Dict[int, Dict[str, Any]] = {}
    cancelled = False
    started_at = time.perf_counter()
    first_token_at: Optional[float] = None
    usage: Dict[str, Any] = {}
    timings: Dict[str, Any] = {}
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            buf = b""
            while True:
                if stop_event is not None and stop_event.is_set():
                    cancelled = True
                    break
                chunk = resp.read(1024)
                if not chunk:
                    break
                buf += chunk
                while b"\n" in buf:
                    if stop_event is not None and stop_event.is_set():
                        cancelled = True
                        break
                    line, buf = buf.split(b"\n", 1)
                    line = line.strip()
                    if not line or not line.startswith(b"data:"):
                        continue
                    payload_str = line[5:].strip().decode("utf-8", errors="replace")
                    if payload_str == "[DONE]":
                        break
                    try:
                        obj = json.loads(payload_str)
                    except json.JSONDecodeError:
                        continue
                    if isinstance(obj.get("usage"), dict):
                        usage.update(obj["usage"])
                    if isinstance(obj.get("timings"), dict):
                        timings.update(obj["timings"])
                    for choice in obj.get("choices") or []:
                        delta = choice.get("delta") or {}
                        content = delta.get("content")
                        if content:
                            if first_token_at is None:
                                first_token_at = time.perf_counter()
                            full_text.append(content)
                            try:
                                on_token(content)
                            except Exception:
                                pass
                        for tc in delta.get("tool_calls") or []:
                            idx = int(tc.get("index", 0))
                            acc = tool_calls_acc.setdefault(
                                idx, {"id": "", "type": "function", "function": {"name": "", "arguments": ""}}
                            )
                            if tc.get("id"):
                                acc["id"] = tc["id"]
                            fn = tc.get("function") or {}
                            if fn.get("name"):
                                acc["function"]["name"] += fn["name"]
                            if fn.get("arguments"):
                                acc["function"]["arguments"] += fn["arguments"]
                if cancelled:
                    break
    except urllib.error.HTTPError as exc:
        try:
            body = exc.read().decode("utf-8", errors="replace")
        except Exception:
            body = ""
        raise RuntimeError(f"HTTP {exc.code}: {body[:500]}")

    msg: Dict[str, Any] = {"role": "assistant", "content": "".join(full_text)}
    predicted_n = timings.get("predicted_n")
    completion_tokens = usage.get("completion_tokens")
    try:
        token_count = int(completion_tokens if completion_tokens is not None else predicted_n)
    except (TypeError, ValueError):
        token_count = 0
    try:
        tps = float(timings.get("predicted_per_second") or 0)
    except (TypeError, ValueError):
        tps = 0.0
    if tps <= 0 and token_count > 0 and first_token_at is not None:
        generation_seconds = max(time.perf_counter() - first_token_at, 0.001)
        tps = token_count / generation_seconds
    if token_count > 0:
        msg["generation_tokens"] = token_count
    if tps > 0:
        msg["generation_tps"] = tps
    if cancelled:
        msg["cancelled"] = True
    if tool_calls_acc:
        tcs = [tool_calls_acc[i] for i in sorted(tool_calls_acc)]
        msg["tool_calls"] = tcs
        if on_tool_calls is not None:
            try:
                on_tool_calls(tcs)
            except Exception:
                pass
    return msg
