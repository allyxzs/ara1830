"""Local HTTP server (stdlib only), bound to 127.0.0.1."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import demo_input, plan
from .web import pagina_html

PORT = 18300


class Handler(BaseHTTPRequestHandler):
    def _json(self, body):
        data = json.dumps(body).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/api/health":
            self._json({"ok": True, "agente": "ara1830", "porta": PORT})
        elif self.path == "/api/demo":
            self._json(plan(demo_input()))
        elif self.path == "/":
            data = pagina_html().encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/api/plan":
            self.send_error(404)
            return
        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            data = demo_input()
        merged = {**demo_input(), **data}
        self._json(plan(merged))

    def log_message(self, *args):
        pass


def serve():
    print(f"ARA 1830 at http://127.0.0.1:{PORT}")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
