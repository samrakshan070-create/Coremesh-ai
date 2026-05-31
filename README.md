# CoreMesh AI – Distributed Inference Platform

> A miniature AI cloud infrastructure that routes inference requests to GPU, CPU, or edge workers.

## Architecture

```mermaid
graph TD
    Client --> Gateway[Gateway API]
    Gateway -->|auth| Router[Smart Router]
    Router -->|analyse & select node| Queue[Redis Queue]
    Queue -->|task| GPU_Worker[GPU Worker]
    Queue -->|task| CPU_Worker[CPU Worker]
    Queue -->|task| Edge_Node[Edge Node]
    GPU_Worker --> Cache[Redis Cache]
    CPU_Worker --> Cache
    Edge_Node --> Cache
    GPU_Worker --> Models[Heavy Models]
    CPU_Worker --> Models
    Edge_Node --> Light_Models[Light Models]
    Gateway -->|poll result| Result_Store[Redis Result Store]
```

## Quick Start

```bash
docker compose up -d
curl http://localhost:8000/health
```

## Tech Stack

FastAPI · Redis · Docker · Python

## Demo

[Watch demo](your-link-here)

---
Built by [Samrakshan]
