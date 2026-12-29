# Dubai SmartServe – Secure DevSecOps Platform

[![Dubai SmartServe CI](https://github.com/devsec-projcet/Dubai-SmartServe/actions/workflows/ci.yml/badge.svg)](https://github.com/devsec-projcet/Dubai-SmartServe/actions/workflows/ci.yml)

A Python FastAPI-based smart-city service management API with Docker containerization, automated testing, and integrated DevSecOps security scanning.

## Project Overview

Dubai SmartServe is a REST API prototype for managing smart-city service requests. This project demonstrates backend development, API testing, container security, and CI automation using GitHub Actions.

It includes Debian Slim and Alpine Docker image variants to compare image size and vulnerability scan results.

## Key Features

- REST API for creating, viewing, updating, and deleting service requests.
- Python FastAPI application with Pydantic validation.
- Automated API testing using pytest.
- Docker containerization with Debian Slim and Alpine.
- Non-root container execution.
- GitHub Actions CI pipeline.
- Secret scanning using Gitleaks.
- Python security analysis using Bandit.
- Dependency vulnerability checking using pip-audit.
- Container vulnerability scanning using Trivy.
- JSON security reports uploaded as GitHub Actions artifacts.

## Technology Stack

| Area | Technologies |
|---|---|
| Backend | Python 3.13, FastAPI, Pydantic |
| API Server | Uvicorn |
| Testing | pytest, HTTPX |
| Containers | Docker, Debian Slim, Alpine |
| CI/CD | GitHub Actions |
| Secret Scanning | Gitleaks |
| Static Code Analysis | Bandit |
| Dependency Scanning | pip-audit |
| Container Scanning | Trivy |
| Version Control | Git, GitHub |

## Architecture

```mermaid
flowchart TD
    A[API Client] --> B[FastAPI Application]
    B --> C[Pydantic Validation]
    C --> D[Service Request API]
    D --> E[In-Memory Storage]
```

The application currently stores service requests in an in-memory Python list. Data is not persisted after application restarts.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/api/v1/health` | Application health check |
| POST | `/api/v1/requests` | Create a service request |
| GET | `/api/v1/requests` | List all requests |
| GET | `/api/v1/requests/{request_id}` | Retrieve request by ID |
| PATCH | `/api/v1/requests/{request_id}/status` | Update request status |
| DELETE | `/api/v1/requests/{request_id}` | Delete a request |

Supported statuses: `Open`, `In Progress`, and `Resolved`.

Interactive API documentation: `http://localhost:8000/docs`

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/devsec-projcet/Dubai-SmartServe.git
cd Dubai-SmartServe
```

### 2. Create and activate a virtual environment

```bash
cd backend
python3 -m venv .venv-linux
source .venv-linux/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements-dev.txt
```

### 4. Run tests

```bash
python -m pytest -v
```

The current test suite contains eight tests covering the welcome endpoint, health check, request creation, listing, status updates, deletion, invalid status, and not-found handling.

### 5. Start the API

```bash
python -m uvicorn app.main:app --reload
```

Open these URLs:

- API: `http://localhost:8000`
- Swagger documentation: `http://localhost:8000/docs`
- Health check: `http://localhost:8000/api/v1/health`

## Docker Build and Run

Run the following commands from the repository root.

### Debian Slim

Build:

```bash
docker build -t dubai-smartserve:latest ./backend
```

Run:

```bash
docker run --rm -p 8000:8000 dubai-smartserve:latest
```

### Alpine

Build:

```bash
docker build -t dubai-smartserve:alpine -f backend/Dockerfile.alpine ./backend
```

Run:

```bash
docker run --rm -p 8001:8000 dubai-smartserve:alpine
```

Health check:

```bash
curl http://localhost:8001/api/v1/health
```

Both Dockerfiles configure a non-root application user. The Alpine Dockerfile also upgrades installed Alpine packages during the build.

## Docker Image Comparison

Measured results from the project builds:

| Image | Approximate Size |
|---|---:|
| Debian Slim | 220 MB |
| Alpine | 119 MB |

The Alpine image was approximately 46% smaller in these builds. Image size alone does not prove better security; vulnerability findings and application compatibility must also be considered.

## CI/CD Pipeline

GitHub Actions runs the workflow on pushes and pull requests targeting the `main` branch.

```mermaid
flowchart TD
    A[Push or Pull Request] --> B[Checkout Source]
    B --> C[Gitleaks Secret Scan]
    C --> D[Install Python Dependencies]
    D --> E[Run pytest]
    E --> F[Bandit Scan]
    F --> G[pip-audit Scan]
    G --> H[Build Debian Image]
    H --> I[Build Alpine Image]
    I --> J[Trivy Debian Scan]
    J --> K[Trivy Alpine Scan]
    K --> L[Upload Security Reports]
```

### Security Tools

| Tool | Purpose |
|---|---|
| Gitleaks | Detects exposed secrets |
| Bandit | Checks Python source code for common security issues |
| pip-audit | Checks Python dependencies for known vulnerabilities |
| Trivy | Scans container operating-system packages and libraries |

Trivy generates JSON reports for both Docker images. GitHub Actions uploads the reports as an artifact with 30-day retention.

### Vulnerability Reporting

Trivy is configured with `exit-code: '0'`. Therefore, HIGH and CRITICAL findings are reported but do not automatically fail the workflow.

An investigation identified a HIGH-severity setuptools finding associated with pip's bundled SBOM inventory. It remains unresolved and unsuppressed. This is a suspected SBOM inventory issue, not a confirmed false positive.

A successful CI run means the configured workflow completed; it does not mean all security scans are vulnerability-free.

## Current Limitations

- Service requests are stored in memory and lost after application restart.
- No persistent database is configured.
- Authentication and authorization are not implemented.
- Trivy findings are currently report-only and do not block CI.
- This is a portfolio and learning prototype, not a production-ready service.

## Future Improvements

- Add persistent database storage.
- Implement authentication and role-based access control.
- Introduce security-based CI failure thresholds.
- Investigate and remediate outstanding vulnerabilities.
- Add Kubernetes deployment and orchestration.
- Expand API and integration test coverage.

## Repository Structure

```text
Dubai-SmartServe/
├── .github/
│   └── workflows/
│       └── ci.yml
├── backend/
│   ├── app/
│   │   └── main.py
│   ├── tests/
│   │   └── test_main.py
│   ├── Dockerfile
│   ├── Dockerfile.alpine
│   ├── requirements.txt
│   └── requirements-dev.txt
└── README.md
```

## Project Links

- [GitHub Repository](https://github.com/devsec-projcet/Dubai-SmartServe)
- [GitHub Actions](https://github.com/devsec-projcet/Dubai-SmartServe/actions)

---

**Project Focus:** Python Backend Development | REST APIs | Automated Testing | Docker | CI/CD | DevSecOps | Container Security
