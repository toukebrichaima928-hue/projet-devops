# DevOps To-Do App

![CI Pipeline](https://github.com)
![Python](https://shields.io)
![Docker](https://shields.io)
![Redis](https://shields.io)

A containerized **To-Do web application** built with Python and Redis, orchestrated via Docker Compose, and validated through an automated Continuous Integration (CI) pipeline using GitHub Actions.

---

## Architecture

1. **Client Layer:** Users interact with the To-Do interface over HTTP on port `5000`.
2. **Application Layer:** A lightweight Python service handles task creation, retrieval, and state management.
3. **Persistence Layer:** Redis provides low-latency, in-memory storage over an isolated Docker bridge network.
4. **CI Automation:** Every push to `main` triggers GitHub Actions to install dependencies and execute the `pytest` suite.

---

## Tech Stack

| Category | Technology | Purpose |
| :--- | :--- | :--- |
| **Backend** | Python | Core web application logic and HTTP routing |
| **Database** | Redis | In-memory key-value store for task persistence |
| **Containerization** | Docker & Docker Compose | Multi-container packaging and service orchestration |
| **Testing** | Pytest | Automated unit and integration testing |
| **CI/CD** | GitHub Actions | Automated test execution on every commit/push |

---

## Repository Structure

```text
projet-devops/
├── .github/
│   └── workflows/          # GitHub Actions CI pipeline configuration
├── app/
│   ├── main.py             # Core Python web application
│   ├── requirements.txt    # Python runtime and test dependencies
│   └── test_main.py        # Automated test suite (pytest)
├── .dockerignore           # Excludes unnecessary files from Docker image context
├── .gitignore              # Excludes local artifacts from Git version control
├── Dockerfile              # Multi-step container build specification
├── docker-compose.yml      # Service definitions for Web App and Redis
├── pytest.ini              # Pytest runner configuration
└── README.md               # Project documentation
```

---

## Continuous Integration

This repository uses **GitHub Actions** to enforce code quality on every push.
