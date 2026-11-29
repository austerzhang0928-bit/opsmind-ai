# OpsMind AI

AI-Powered Infrastructure Monitoring and Incident Management Platform.

## Project Overview

OpsMind AI is an infrastructure observability and incident management
project designed to integrate traditional monitoring systems with
local large language models (LLMs).

The project aims to improve incident detection, root cause analysis,
and operational efficiency through AI-assisted workflows.

## Current Status

Version: 0.1.0

Development Stage: Initial Monitoring API

## Implemented Features

- FastAPI REST API
- Application health check
- CPU utilization monitoring
- Memory utilization monitoring
- Disk utilization monitoring
- Network traffic counters
- System uptime monitoring
- OpenAPI and Swagger documentation
- Automated API testing
- Environment configuration template

## Validated Environment

- Ubuntu 24.04 LTS on WSL2
- Python 3.12
- Docker Engine and Docker Compose
- NVIDIA GPU availability
- Ollama API connectivity
- Llama 3.1 8B and Qwen 3.5 9B model availability

## Technology Stack

| Component | Technology |
|-----------|------------|
| Backend | Python, FastAPI |
| Web Server | Uvicorn |
| Resource Monitoring | psutil |
| HTTP Client | HTTPX |
| Testing | Pytest |
| Container Runtime | Docker |
| Container Management | Docker Compose |
| Local AI Runtime | Ollama |
| Version Control | Git |

## Project Structure

    opsmind-ai/
    ├── app/
    │   ├── api/
    │   ├── core/
    │   ├── integrations/
    │   ├── models/
    │   ├── services/
    │   └── main.py
    ├── monitoring/
    │   ├── prometheus/
    │   ├── alertmanager/
    │   └── grafana/
    ├── configs/
    ├── docs/
    ├── scripts/
    ├── tests/
    ├── requirements.txt
    └── docker-compose.yml

## Getting Started

Create a Python virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Create a local configuration file:

    cp --update=none .env.example .env
    chmod 600 .env

Start the application:

    python -m uvicorn app.main:app \
        --host 127.0.0.1 \
        --port 18000 \
        --reload

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Application information |
| GET | /health | Application health |
| GET | /api/v1/system/info | System resource metrics |
| GET | /docs | Swagger documentation |
| GET | /openapi.json | OpenAPI specification |

## Automated Testing

    python -m pytest -v

Initial validation results:

- 7 tests passed
- 0 failures
- 0 warnings

## Planned Service Ports

| Service | Port |
|---------|------|
| OpsMind AI API | 18000 |
| Prometheus | 9090 |
| Grafana | 3000 |
| Alertmanager | 9093 |
| Node Exporter | 9100 |
| cAdvisor | 28000 |
| Ollama | 11434 |

## Development Roadmap

- [x] Development environment setup
- [x] FastAPI backend
- [x] System resource monitoring
- [x] Automated API testing
- [x] Ollama connectivity validation
- [ ] Prometheus integration
- [ ] Grafana dashboards
- [ ] Alertmanager integration
- [ ] Centralized log collection
- [ ] AI-assisted root cause analysis
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] Model Context Protocol (MCP)
- [ ] Incident correlation
- [ ] Human-approved remediation
- [ ] AI observability
- [ ] CI/CD pipeline
- [ ] Kubernetes deployment
- [ ] Cloud deployment

## Security Principles

- Local API binding by default
- SSH port forwarding for remote development
- Sensitive configuration excluded from Git
- Human approval for future remediation actions
- Auditable operational workflows

## Known Limitations

- Current metrics represent the WSL2 environment.
- CPU topology may differ from the physical host.
- Disk metrics represent the WSL virtual filesystem.
- Network counters are cumulative.
- Environment variables are not yet loaded by the application.
- Monitoring containers are not yet deployed.
- AI-assisted incident analysis is not yet implemented.

## Author

Auster Zhang
