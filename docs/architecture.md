# System Architecture

## 1. Overview

The system follow a client-server architecture.

Client communicate with the backend through HTTP requests and JSON responses.

## 2. Coponents

| Component | Responsibility |
|---|---|
| Uvicorn | HTTP and ASGI server |
| FastAPI | Application framework |
| APIRouter | Modular API Routing |
| requests | HTTP test client |
| pytest | Automated test execution |

## 3. Project Structure

- main.py: Application entry point.
- routes/: API endpoints grouped by responsibility.
- tests/: Automated API tests.
- docs/: Engineering documentation.

## 4. Communication Flow

Client -> Uvicorn -> FastAPI -> API Router

## 5. Design Principles

- Modularity
- Separation of concerns
- Maintainability
- Testability

## 6. Regression Testing

Existing automated API tests are executed after refactoring to verify that covered system remains unchanged.