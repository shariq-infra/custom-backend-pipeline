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
