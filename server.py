#!/usr/bin/env python3
"""Serve audit HTML + save decisions to decisions.json (atomic)."""
import json, os, tempfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys_path = __import__("sys").path
import analyze as AN  # same dir

BASE = os.environ.get("PC_OUT", os.path.join(os.getcwd(), "audit"))
DECISIONS = os.path.join(BASE, "decisions.json")

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.send_file("index.html", "text/html; charset=utf-8")
        elif self.path == "/decisions.json":
            self.send_file("decisions.json", "application/json") if os.path.exists(DECISIONS) else self.send(404, "no decisions yet")
        else:
            self.send(404, "not found")
    def do_POST(self):
        if self.path == "/save":
            return self._save()
        if self.path == "/analyze":
            return self._analyze()
        self.send(404, "not found")
    def _read_json(self):
        n = int(self.headers.get("Content-Length", 0))
        try:
            return json.loads(self.rfile.read(n))
        except Exception:
            return None
    def _save(self):
        obj = self._read_json()
        if not obj or not isinstance(obj.get("decisions"), list):
            return self.send(400, "bad json")
        fd, tmp = tempfile.mkstemp(dir=BASE)
        with os.fdopen(fd, "w") as f:
            json.dump(obj, f, indent=1, ensure_ascii=False)
        os.replace(tmp, DECISIONS)
        self.send(200, f"saved {len(obj['decisions'])} decisions")
    def _analyze(self):
        obj = self._read_json()
        path = (obj or {}).get("path", "")
        if not path:
            return self.send(400, "missing path")
        refresh = bool((obj or {}).get("refresh"))
        try:
            res = AN.analyze(path, refresh=refresh)
        except Exception as e:
            return self.send(500, f"analyze error: {e}")
        if "error" in res:
            return self.send(500, json.dumps(res))
        body = json.dumps({k: v for k, v in res.items() if k != "profile"}, ensure_ascii=False).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def send(self, code, msg, ctype="text/plain; charset=utf-8"):
        b = msg.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)
    def send_file(self, name, ctype):
        try:
            data = open(os.path.join(BASE, name), "rb").read()
        except FileNotFoundError:
            return self.send(404, "not found")
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8890), H).serve_forever()