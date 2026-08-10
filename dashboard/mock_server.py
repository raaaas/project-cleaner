#!/usr/bin/env python3
"""Demo server: serves demo.html + canned /analyze + demo /save (no Ollama).
Run: python3 mock_server.py   → http://localhost:8892/demo.html"""
import json, os, tempfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

BASE = os.path.dirname(os.path.abspath(__file__))
from mock import CANNED, FALLBACK

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/" or path == "/demo.html":
            return self._send_file("demo.html", "text/html; charset=utf-8")
        self.send(404, "not found")
    def do_POST(self):
        if self.path == "/analyze":
            n = int(self.headers.get("Content-Length", 0))
            try:
                path = json.loads(self.rfile.read(n)).get("path", "")
            except Exception:
                path = ""
            res = dict(CANNED.get(path, FALLBACK))
            res.update({"path": path, "ts": 0})
            body = json.dumps(res, ensure_ascii=False).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path == "/save":
            n = int(self.headers.get("Content-Length", 0))
            obj = json.loads(self.rfile.read(n))
            tmp = tempfile.mkstemp(dir=BASE)
            with os.fdopen(tmp[0], "w") as f:
                json.dump(obj, f, indent=1, ensure_ascii=False)
            os.replace(tmp[1], os.path.join(BASE, "demo-decisions.json"))
            self.send(200, "demo saved")
            return
        self.send(404, "not found")
    def _send_file(self, name, ctype):
        try:
            data = open(os.path.join(BASE, name), "rb").read()
        except FileNotFoundError:
            return self.send(404, "missing — run demobuild.py first")
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def send(self, code, msg):
        b = msg.encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8892), H).serve_forever()