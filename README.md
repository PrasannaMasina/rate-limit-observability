# 🚀 Rate Limited Observable API

A production-grade backend API demonstrating advanced rate limiting, structured logging, and full observability using Prometheus and Grafana.

This project showcases real-world backend engineering patterns including distributed rate limiting with Redis, Docker multi-stage builds, and metrics-driven monitoring.

---

## ✨ Features

- Token Bucket rate limiting (Redis-backed)
- Per-client/IP request limiting
- Structured JSON logging
- Prometheus metrics integration
- Grafana visualization dashboard
- Docker multi-stage optimized build
- Health checks for all services
- RESTful API design
- Input validation with Pydantic
- Automated test suite (pytest)

---

## 🏗️ Architecture

Client → FastAPI → Redis (rate limit state)  
        ↘ Prometheus → Grafana

---

## 📦 Tech Stack

- **Backend:** FastAPI (Python)
- **Rate Limiting:** Token Bucket (Redis)
- **Metrics:** Prometheus
- **Visualization:** Grafana
- **Containerization:** Docker & Docker Compose
- **Logging:** Loguru (JSON structured logs)
- **Testing:** Pytest

---

## 🚀 Quick Start

### 1. Clone repository

```bash
git clone <http://github.com/PrasannaMasina/rate-limit-observability>
cd rate-limit-observability