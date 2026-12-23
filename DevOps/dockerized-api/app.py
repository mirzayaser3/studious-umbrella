"""Tiny HTTP service exposing health and Prometheus-style metrics (stdlib only)."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import os
import time

STARTED = time.monotonic()
REQUESTS = 0


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        global REQUESTS
        REQUESTS += 1
        if self.path == "/health":
            status, body, content_type = 200, '{"status":"ok"}\n', "application/json"
        elif self.path == "/metrics":
            status = 200
            body = (
                "# HELP example_http_requests_total HTTP requests handled.\n"
                "# TYPE example_http_requests_total counter\n"
                f"example_http_requests_total {REQUESTS}\n"
                "# HELP example_uptime_seconds Process uptime.\n"
                "# TYPE example_uptime_seconds gauge\n"
                f"example_uptime_seconds {time.monotonic() - STARTED:.3f}\n"
            )
            content_type = "text/plain; version=0.0.4"
        else:
            status, body, content_type = 404, '{"error":"not found"}\n', "application/json"
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body.encode())))
        self.end_headers()
        self.wfile.write(body.encode())


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", int(os.getenv("PORT", "8000"))), Handler).serve_forever()
