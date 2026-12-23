# Kubernetes deployment starter

Deploys two replicas of the service in `../dockerized-api` with health probes and CPU/memory constraints.

## kind quick start

```bash
kind create cluster --name community
docker build -t community-health-api:local ../dockerized-api
kind load docker-image community-health-api:local --name community
kubectl apply -f deployment.yaml
kubectl rollout status deployment/community-health-api
kubectl port-forward service/community-health-api 8000:8000
curl http://localhost:8000/health
```

The `:local` image is intentionally loaded into kind rather than pushed to a registry. For remote clusters, replace the image with one you publish. Remove resources using `kubectl delete -f deployment.yaml`.
