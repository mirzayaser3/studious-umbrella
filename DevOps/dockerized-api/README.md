# Dockerized API with Prometheus metrics

A dependency-free Python HTTP server packaged in Docker, exposing health and real request/uptime metrics (no simulated readings).

## Run

```bash
docker build -t community-health-api .
docker run --rm -p 8000:8000 community-health-api
```

Check `curl http://localhost:8000/health` and `curl http://localhost:8000/metrics`. Each request increments the counter. This container runs as a non-root user. Metrics reset on process restart.

## Prometheus

Use `../observability/prometheus.yml` to scrape the service when Prometheus and the app share a Docker network. No production-grade authentication or persistent metrics are provided.
