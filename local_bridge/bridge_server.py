#!/usr/bin/env python3
"""Private loopback bridge for Blender AI Bridge. No cloud service or credentials."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from collections import deque
from threading import Lock
import json

HOST = "127.0.0.1"
PORT = 8765
ALLOWED_ORIGINS = {
    "https://770shmuel770.github.io",
    "http://127.0.0.1:8765",
    "http://localhost:8765",
}
pending = deque(maxlen=50)
lock = Lock()

class Handler(BaseHTTPRequestHandler):
    def send_json(self, code, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        origin = self.headers.get("Origin", "")
        if origin in ALLOWED_ORIGINS:
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Vary", "Origin")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        origin = self.headers.get("Origin", "")
        if origin not in ALLOWED_ORIGINS:
            return self.send_json(403, {"ok": False, "error": "origin_not_allowed"})
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", origin)
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Max-Age", "600")
        self.end_headers()

    def do_GET(self):
        if self.path == "/api/health":
            return self.send_json(200, {"ok": True, "service": "Blender AI Bridge local", "pending": len(pending)})
        if self.path == "/api/next":
            with lock:
                item = pending.popleft() if pending else None
            return self.send_json(200, {"ok": True, "request": item})
        return self.send_json(404, {"ok": False, "error": "not_found"})

    def do_POST(self):
        if self.path != "/api/request":
            return self.send_json(404, {"ok": False, "error": "not_found"})
        origin = self.headers.get("Origin", "")
        if origin and origin not in ALLOWED_ORIGINS:
            return self.send_json(403, {"ok": False, "error": "origin_not_allowed"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 2 or length > 8000:
                raise ValueError("Request must be between 2 and 8000 bytes")
            payload = json.loads(self.rfile.read(length))
            prompt = str(payload.get("prompt", "")).strip()
            if not prompt or len(prompt) > 3000:
                raise ValueError("Prompt must contain 1–3000 characters")
        except Exception as exc:
            return self.send_json(400, {"ok": False, "error": str(exc)})
        item = {"prompt": prompt}
        with lock:
            pending.append(item)
        return self.send_json(202, {"ok": True, "message": "Request queued for Blender"})

    def log_message(self, fmt, *args):
        print("[Bridge] " + fmt % args)

if __name__ == "__main__":
    print(f"Blender AI Bridge local server: http://{HOST}:{PORT}")
    print("Keep this window open while using the website.")
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
