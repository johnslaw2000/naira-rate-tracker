# 💱 Naira Rate Tracker

![CI/CD](https://github.com/johnslaw2000/naira-rate-tracker/actions/workflows/ci.yml/badge.svg)
![Docker](https://img.shields.io/badge/Docker_Compose-2496ED?logo=docker&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?logo=grafana&logoColor=white)

A Flask + PostgreSQL web app for recording Naira exchange rates, built to practise the **full DevOps lifecycle**: containerisation, CI/CD, automated deployment and monitoring.

## 🏗️ Architecture

```
Developer ──push──▶ GitHub ──▶ GitHub Actions
                                 ├─ build : install deps, smoke-test the app
                                 └─ deploy: SSH → Ubuntu server → git pull → docker compose up -d --build

Ubuntu server (Docker Compose)
 ├─ web         Flask app (:5000), exposes /metrics
 ├─ db          PostgreSQL 15 with a persistent named volume
 ├─ prometheus  scrapes web:5000 every 15s   (:9091)
 └─ grafana     dashboards on top of Prometheus (:3001)
```

## ⚙️ DevOps highlights

- **Docker Compose** stack of 4 services, with a named volume so database data survives restarts
- **CI/CD with GitHub Actions**: every push to `main` installs dependencies and smoke-tests the app, then deploys automatically over SSH
- **Secrets management**: server IP, user and SSH key are stored as GitHub Actions secrets, not in the code
- **Observability**: `prometheus_flask_exporter` exposes request metrics, which Prometheus scrapes and Grafana visualises
- **12-factor config**: all credentials come from environment variables loaded from an uncommitted `.env` file
- `FLASK_SKIP_INIT` flag lets CI import the app without needing a live database

## 🚀 Run it locally

```bash
git clone https://github.com/johnslaw2000/naira-rate-tracker.git
cd naira-rate-tracker
cp .env.example .env      # then set your own passwords in .env
docker compose up -d --build
```

> Secrets are never committed: `docker-compose.yml` reads them from `.env`, and Compose refuses to start if a required value is missing.

| Service | URL |
|---|---|
| App | http://localhost:5000 |
| Prometheus | http://localhost:9091 |
| Grafana | http://localhost:3001 |

## 🧰 Tech stack

Python · Flask · PostgreSQL · Docker · Docker Compose · GitHub Actions · Prometheus · Grafana · Ubuntu Linux

## 🗺️ Roadmap

- [x] Move credentials out of the repo into a `.env` file
- [ ] Add pytest unit tests to the pipeline
- [ ] Build and push images to GitHub Container Registry, tagged by commit SHA
- [ ] Put Nginx + HTTPS (Let's Encrypt) in front of the app
- [ ] Provision the server with Terraform

## 👤 Author

**John Ray**, Junior DevOps Engineer · [GitHub](https://github.com/johnslaw2000) · johnslaw2000@gmail.com
