# Customer Data Pipeline

A three-service data pipeline for ingesting and serving customer data.

## Prerequisites
- Docker & Docker Compose
- Python 3.10+ (for local development)

## Setup and Running
1. Build and start all services:
   ```bash
   docker-compose up -d --build
   ```

2. Trigger the initial data ingestion:
   ```bash
   curl -X POST http://localhost:8000/api/ingest
   ```

## API Usage

### Mock Server (Port 5000)
- `GET /api/customers?page=1&limit=10`: Returns paginated mock data (`data`, `total`, `page`, `limit`).
- `GET /api/health`: Service health check.

### Pipeline Service (Port 8000)
- `POST /api/ingest`: Fetches and upserts data into PostgreSQL. Returns `{"status": "success", "count": N}`.
- `GET /api/customers`: Paginated data from the database (`items`, `total`, `page`, `size`).
- `GET /api/customers/{id}`: Retrieval of a specific customer.

## Project Structure
```
project-root/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
    ├── main.py
    ├── models/customer.py
    ├── services/ingestion.py
    ├── database.py
    ├── Dockerfile
    └── requirements.txt
```
