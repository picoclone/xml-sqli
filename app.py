#!/usr/bin/env python3
"""XML SQLi — real mini-challenge (xml-sqli)."""
import base64, hashlib, hmac, json, os, re, sqlite3, sys, time
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs, unquote, quote

sys.path.insert(0, "/challenge/_shared")
from fetch_material import fetch_material

CHALLENGE_KEY = os.environ.get("CHALLENGE_KEY", 'xpath-to-sql')
_MAT = {}

DB = sqlite3.connect(":memory:", check_same_thread=False)
DB.execute("CREATE TABLE users(username TEXT, secret TEXT)")
DB.execute("INSERT INTO users VALUES('guest','hi')")
DB.execute("INSERT INTO users VALUES('admin',?)", (CHALLENGE_KEY,))
DB.commit()


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="text/plain", headers=None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        data = body if isinstance(body, bytes) else body.encode()
        self.wfile.write(data)

    def log_message(self, *a):
        pass


    def do_GET(self):
        if self.path == "/flag":
            return self._send(200, _MAT.get("delivery_blob", "") + "\n")
        self._send(200, "POST XML <user><name>..</name></user> to /lookup\n")

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode(errors="replace")
        m = re.search(r"<name>(.*?)</name>", body, re.S)
        name = m.group(1) if m else ""
        q = f"SELECT secret FROM users WHERE username='{name}'"
        try:
            row = DB.execute(q).fetchone()
        except Exception as exc:
            return self._send(500, f"sql error: {exc}\n")
        return self._send(200, (row[0] if row else "none") + "\n")


def main():
    _MAT.update(fetch_material())
    print('XML SQLi on :8080')
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()

if __name__ == "__main__":
    main()
