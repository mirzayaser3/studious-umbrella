"""Dependency-free REST API for a demo in-memory notes collection."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Lock

notes = {}
next_id = 1
lock = Lock()


class Handler(BaseHTTPRequestHandler):
    def respond(self, status, payload):
        encoded = (json.dumps(payload) + "\n").encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def do_GET(self):
        if self.path == "/notes":
            with lock:
                self.respond(200, list(notes.values()))
        else:
            self.respond(404, {"error": "not found"})

    def do_POST(self):
        global next_id
        if self.path != "/notes":
            return self.respond(404, {"error": "not found"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 8192:
                return self.respond(413, {"error": "body must be 1..8192 bytes"})
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict) or not isinstance(data.get("text"), str) or not data["text"].strip():
                return self.respond(400, {"error": "text must be a non-empty string"})
        except (ValueError, json.JSONDecodeError):
            return self.respond(400, {"error": "invalid JSON"})
        with lock:
            note = {"id": next_id, "text": data["text"]}
            next_id += 1
            notes[note["id"]] = note
        self.respond(201, note)


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", int(os.getenv("PORT", "8001"))), Handler).serve_forever()
