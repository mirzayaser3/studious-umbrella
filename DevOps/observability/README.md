# Local observability with Prometheus

Scrape **real HTTP request counts and process uptime** from the Dockerized API. This is application telemetry, not electricity-meter measurements or verified CO₂ emissions.

```bash
docker compose up --build
```

Open http://localhost:9090 and run `example_http_requests_total` or `example_uptime_seconds`. Generate traffic from another terminal:

```bash
docker compose exec community-health-api python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"
```

Prometheus only binds to localhost; this demo has no authentication. Clean up with `docker compose down`.
