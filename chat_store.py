"""Сохранение сессий чата (JSON-файлы в каталоге пользователя)."""

from __future__ import annotations

import json
import os
import time
import uuid
from typing import Any, Dict, List

SESSIONS_DIRNAME = "chat_sessions"


def get_sessions_dir(config_dir: str) -> str:
    path = os.path.join(config_dir, SESSIONS_DIRNAME)
    os.makedirs(path, exist_ok=True)
    return path


def _session_path(config_dir: str, session_id: str) -> str:
    safe = "".join(c for c in session_id if c.isalnum() or c in ("-", "_")).strip() or "session"
    return os.path.join(get_sessions_dir(config_dir), f"{safe}.json")


def new_session(title: str = "") -> Dict[str, Any]:
    now = time.time()
    return {
        "id": uuid.uuid4().hex[:12],
        "title": title or "Новый чат",
        "created": now,
        "updated": now,
        "messages": [],
    }


def list_sessions(config_dir: str) -> List[Dict[str, Any]]:
    directory = get_sessions_dir(config_dir)
    out: List[Dict[str, Any]] = []
    try:
        names = os.listdir(directory)
    except OSError:
        return out
    for name in names:
        if not name.endswith(".json"):
            continue
        try:
            with open(os.path.join(directory, name), "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict) and "id" in data:
                out.append({
                    "id": str(data.get("id")),
                    "title": str(data.get("title") or data.get("id")),
                    "updated": float(data.get("updated") or 0),
                    "count": len(data.get("messages") or []),
                })
        except (OSError, json.JSONDecodeError, ValueError, TypeError):
            continue
    out.sort(key=lambda s: s.get("updated", 0), reverse=True)
    return out


def load_session(config_dir: str, session_id: str) -> Dict[str, Any]:
    path = _session_path(config_dir, session_id)
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("bad session file")
    data.setdefault("messages", [])
    return data


def save_session(config_dir: str, session: Dict[str, Any]) -> str:
    session["updated"] = time.time()
    # Автозаголовок из первого сообщения пользователя
    if (session.get("title") in ("", "Новый чат", "New chat")) and session.get("messages"):
        for m in session["messages"]:
            if isinstance(m, dict) and m.get("role") == "user" and m.get("content"):
                text = str(m["content"]).strip().replace("\n", " ")
                session["title"] = text[:48] + ("…" if len(text) > 48 else "")
                break
    path = _session_path(config_dir, str(session.get("id")))
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(session, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)
    return path


def delete_session(config_dir: str, session_id: str) -> None:
    path = _session_path(config_dir, session_id)
    try:
        os.remove(path)
    except OSError:
        pass
