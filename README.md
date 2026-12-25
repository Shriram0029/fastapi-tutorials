<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/banners/title-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/banners/title-light.svg" />
    <img alt="FastAPI Tutorials — Modern Python Backend Engineering" src="./assets/readme/banners/title-light.svg" width="100%" />
  </picture>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white" alt="Pydantic" />
  <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="Pytest" />
</p>

---

## Overview

A structured, 22-module hands-on curriculum for learning **FastAPI** and Python backend development—progressing from path/query parameters and Pydantic validation to SQLAlchemy databases, async programming, OAuth2/JWT authentication, testing with Pytest, and third-party API integration.

---

## Learning Tracks

<table>
  <tr>
    <td width="50%">
      <a href="./01-path_parameters/README.md">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/cards/track-01-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="./assets/readme/cards/track-01-light.svg" />
          <img alt="Track 01: Core Routing and Validation" src="./assets/readme/cards/track-01-light.svg" width="100%" />
        </picture>
      </a>
    </td>
    <td width="50%">
      <a href="./07-response_models/README.md">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/cards/track-02-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="./assets/readme/cards/track-02-light.svg" />
          <img alt="Track 02: Responses, Errors and Architecture" src="./assets/readme/cards/track-02-light.svg" width="100%" />
        </picture>
      </a>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <a href="./12-sqlite_and_sqlalchemy/README.md">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/cards/track-03-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="./assets/readme/cards/track-03-light.svg" />
          <img alt="Track 03: Databases, Async and Security" src="./assets/readme/cards/track-03-light.svg" width="100%" />
        </picture>
      </a>
    </td>
    <td width="50%">
      <a href="./18-file-upload_server-static-files/README.md">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/cards/track-04-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="./assets/readme/cards/track-04-light.svg" />
          <img alt="Track 04: Files, Config, Testing and APIs" src="./assets/readme/cards/track-04-light.svg" width="100%" />
        </picture>
      </a>
    </td>
  </tr>
</table>

---

## Request-Response Lifecycle

```mermaid
flowchart LR
    Client["Client Request"] --> MW["Middleware & CORS"]
    MW --> Router["FastAPI Router"]
    Router --> DI["Dependency Injection & Auth"]
    DI --> Val["Pydantic Validation"]
    Val --> Handler["Async / Sync Endpoint"]
    Handler --> DB["SQLAlchemy / SQLite"]
    Handler --> Resp["Response Model & Status Code"]
```

---

## Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/Shriram0029/fastapi-tutorials.git
cd fastapi-tutorials

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run any tutorial module (example: Module 01)
cd 01-path_parameters
uvicorn main:app --reload
```

Open interactive Swagger UI at `http://127.0.0.1:8000/docs` or ReDoc at `http://127.0.0.1:8000/redoc`.

---

## Module Index

<!-- GENERATED:MODULES_START -->
| # | Module | Topic | Guide |
| :--- | :--- | :--- | :--- |
| 01 | `01-path_parameters` | Path Parameters | [README](./01-path_parameters/README.md) |
| 02 | `02-query_parameters` | Query Parameters | [README](./02-query_parameters/README.md) |
| 03 | `03-request_body` | Request Body | [README](./03-request_body/README.md) |
| 04 | `04-pydantic_models` | Pydantic Models | [README](./04-pydantic_models/README.md) |
| 05 | `05-crud_operations` | CRUD Operations | [README](./05-crud_operations/README.md) |
| 06 | `06-path_query_body_mix` | Path, Query & Body Mix | [README](./06-path_query_body_mix/README.md) |
| 07 | `07-response_models` | Response Models | [README](./07-response_models/README.md) |
| 08 | `08-status-codes_response` | Status Codes & Response | [README](./08-status-codes_response/README.md) |
| 09 | `09-exception-handling_global-error-handle` | Exception Handling | [README](./09-exception-handling_global-error-handle/README.md) |
| 10 | `10-dependency_injection` | Dependency Injection | [README](./10-dependency_injection/README.md) |
| 11 | `11-middleware` | Middleware | [README](./11-middleware/README.md) |
| 12 | `12-sqlite_and_sqlalchemy` | SQLite & SQLAlchemy | [README](./12-sqlite_and_sqlalchemy/README.md) |
| 13 | `13-sqlalchemy` | SQLAlchemy ORM | [README](./13-sqlalchemy/README.md) |
| 14 | `14-crud_in_database` | Database CRUD | [README](./14-crud_in_database/README.md) |
| 15 | `15-async_await_programming` | Async / Await Programming | [README](./15-async_await_programming/README.md) |
| 16 | `16-authentication_basics` | Authentication Basics | [README](./16-authentication_basics/README.md) |
| 17 | `17-Oauth_JWT` | OAuth2 & JWT | [README](./17-Oauth_JWT/README.md) |
| 18 | `18-file-upload_server-static-files` | File Uploads & Static Files | [README](./18-file-upload_server-static-files/README.md) |
| 19 | `19-cors_error_handling` | CORS & Error Handling | [README](./19-cors_error_handling/README.md) |
| 20 | `20-env-variables_python-dot-env` | Environment Variables | [README](./20-env-variables_python-dot-env/README.md) |
| 21 | `21-testing_pytest` | Testing with Pytest | [README](./21-testing_pytest/README.md) |
| 22 | `22-third-party-api-integration` | Third-Party API Integration | [README](./22-third-party-api-integration/README.md) |
<!-- GENERATED:MODULES_END -->

---

<p align="center">
  <sub>Regenerate documentation SVGs: <code>python scripts/generate_readme_assets.py</code></sub>
</p>
