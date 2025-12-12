# High-Traffic Web Service Project

## Overview
This project is a high-performance web service with async endpoints, caching, and optimized database operations.

## Features
- FastAPI async endpoints
- ThreadPoolExecutor for CPU tasks
- Redis caching
- PostgreSQL connection pooling
- Prometheus monitoring
- Docker & Kubernetes deployment

## Run
```bash
uvicorn src.api.main:app --host 0.0.0.0 --port 8080
# High-Traffic Web Service Project
