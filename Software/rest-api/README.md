# Notes REST API

Tiny, local-only HTTP API using Python's standard library. Demonstrates GET, POST, status codes, JSON validation and a lock for shared state.

```bash
python server.py
curl http://127.0.0.1:8001/notes
curl -X POST http://127.0.0.1:8001/notes -H 'Content-Type: application/json' -d '{"text":"Learn HTTP"}'
```

Notes are **in memory only** and disappear on restart. The server binds to loopback by default, does not support authentication, and must not be exposed publicly.
