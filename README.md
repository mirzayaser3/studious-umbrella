# 🌐 Community CS Projects Hub

An open community repository of small, runnable projects across **DevOps**, **Artificial Intelligence**, **Software Engineering**, and **Other CS domains**. Each project lives in its own folder, with a README and a practical example.

## Explore the projects

| Topic | Project | What you will learn |
|---|---|---|
| DevOps | [Dockerized API](DevOps/dockerized-api/README.md) | Containers, health endpoints, live metrics |
| DevOps | [Kubernetes starter](DevOps/kubernetes-starter/README.md) | Deployments, Services, readiness probes |
| DevOps | [Prometheus observability](DevOps/observability/README.md) | Scraping real application telemetry |
| DevOps | [Terraform fundamentals](DevOps/terraform-local/README.md) | Variables, validation, outputs |
| DevOps | [GitHub Actions starter](DevOps/github-actions-starter/README.md) | Automated syntax checks and unit tests |
| AI | [Naive Bayes classifier](AI/naive-bayes-classifier/README.md) | Text classification and NLP basics |
| AI | [Content-based recommender](AI/recommender/README.md) | Cosine similarity and ranking |
| Software | [Task manager CLI](Software/task-cli/README.md) | Command-line apps, JSON storage, TDD |
| Software | [Notes REST API](Software/rest-api/README.md) | HTTP methods and JSON endpoints |
| Other | [Algorithms](Other/algorithms/README.md) | Binary search, Fibonacci, tests |
| Other | [Existing community examples](Other/maviya/) | Contributor-created Python snippets |

## Run something quickly

Most Python examples use **only the standard library**. For example:

```bash
python AI/naive-bayes-classifier/classifier.py
python AI/recommender/recommender.py
python Other/algorithms/algorithms.py
python Software/task-cli/tasks.py --file /tmp/community-tasks.json add "Explore this repo"
```

For Docker, Kubernetes, Terraform, and observability instructions, open each linked README. Do not expose demo services publicly without proper security controls.

## Contribute

- Pick a topic (see [AI](AI/README.md), [DevOps](DevOps/README.md), [Software](Software/README.md), [Other](Other/)).
- Create a **self-contained**, kebab-case folder containing a `README.md`, code, and preferably tests.
- Explain setup, running and limitations. Avoid committing secrets, large datasets, or generated artifacts.
- Follow [CONTRIBUTING.md](CONTRIBUTING.md) and open a pull request.

All new examples are educational and designed to be small enough to extend and discuss.
