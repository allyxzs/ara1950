"""Local-only HTTP server (127.0.0.1:19500)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import plan, demo
from .web import PAGE

PORT = 19500


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        data = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": "ara1950", "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, json.dumps(demo(), ensure_ascii=False))
        else:
            self._send(404, json.dumps({"error": "not found"}))

    def do_POST(self):
        if self.path != "/api/plan":
            self._send(404, json.dumps({"error": "not found"}))
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            self._send(200, json.dumps(plan(data), ensure_ascii=False))
        except (ValueError, json.JSONDecodeError) as e:
            self._send(400, json.dumps({"error": str(e)}))

    def log_message(self, *args):
        pass


def serve(port=PORT):
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"ara1950 · Churrasco Gathering Planner: http://127.0.0.1:{port}")
    srv.serve_forever()
