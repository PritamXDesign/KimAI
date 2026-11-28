#!/usr/bin/env python3
"""Local multi-threaded static server for the pulled kim.cc homepage."""
import http.server
import os
import urllib.parse

PORT = int(os.environ.get("PORT", 8765))
ROOT = os.path.dirname(os.path.abspath(__file__))


class KimHandler(http.server.SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        if path.startswith("/KimAI/"):
            path = path[len("/KimAI"):]
        elif path == "/KimAI":
            path = "/"

        if path in ("/_next/image", "/_next/image/"):
            qs = urllib.parse.parse_qs(parsed.query)
            target = qs.get("url", [None])[0]
            if target:
                target = urllib.parse.unquote(target)
                if target.startswith("/KimAI/"):
                    target = target[len("/KimAI"):]
                path = target
        elif path in ("/api/status", "/api/status/"):
            status_file = os.path.join(ROOT, "api", "status", "index.json")
            if os.path.exists(status_file):
                with open(status_file, "rb") as f:
                    data = f.read()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return

        self.path = path + (f"?{parsed.query}" if parsed.query else "")
        return super().do_GET()

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    http.server.ThreadingHTTPServer.allow_reuse_address = True
    with http.server.ThreadingHTTPServer(("127.0.0.1", PORT), KimHandler) as httpd:
        print(f"Serving kim.cc homepage at http://127.0.0.1:{PORT}", flush=True)
        httpd.serve_forever()
