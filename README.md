# Custom backend pipeline

A Python API measured with Prometheus and Grafana, and published as a Docker image by GitHub Actions.

## What is running

The app process serves two ports:

- **8080** is the API. `GET /` returns `{"status": "healthy", "service": "custom-backend", "monitored": true}` and increments `app_requests_total`.
- **8000** is the metrics exporter. `GET /metrics` publishes that counter. Opening this page does not increment it.

Prometheus scrapes `app:8000` every 5 seconds under the job `python-backend-metrics`. Grafana graphs `app_requests_total`.

## Run it

```bash
docker compose up --build

```

| Service | Address |
| --- | --- |
| API | http://localhost:8080/ |
| Metrics | http://localhost:8000/metrics |
| Prometheus targets | http://localhost:9090/targets |
| Grafana | http://localhost:3000 |

On a new Grafana database the login is `admin` / `admin`. `grafana_data/` is gitignored, so a fresh clone starts clean.

Send a few requests, then refresh the dashboard. The counter steps up and stays flat until the next request:

```bash
curl -s http://localhost:8080/
```

Stop the stack with Control+C, or `docker compose down` if it is detached.

## Pipeline

A push to `main` runs `.github/workflows/ci.yml`:

1. Check out the repository.
2. Set up Python 3.12.
3. Syntax-check `app.py` with `python -m py_compile`.
4. Log in to Docker Hub with the `DOCKER_USERNAME` and `DOCKER_PASSWORD` repository secrets.
5. Push `custom-backend-api:latest` and `custom-backend-api:<commit sha>`.

The workflow needs both secrets. `latest` moves on every publish. The commit SHA tag stays on that build.

`playbook.yml` is a local Ansible check that `docker info` succeeds. It does not deploy this stack.

## Layout

| File | Role |
| --- | --- |
| `app.py` | API on port 8080 and metrics on port 8000 |
| `Dockerfile` | Python 3.12 image for the app |
| `docker-compose.yml` | App, Prometheus, and Grafana |
| `prometheus/prometheus.yml` | Scrape job for `app:8000` |
| `grafana_dashboard.json` | Dashboard for `app_requests_total` |
| `.github/workflows/ci.yml` | Syntax check and image publish |