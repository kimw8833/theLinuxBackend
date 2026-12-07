# Software Requirements

## 1. Purpose

The system shall provide a selft-hosted REST API for exploring backend development, networking, database integration, and automated testing. 

## 2. Functional Requirements

### Health Check API

| ID | Requirement |
|---|---|
| REQ-001 | The system shall provide an endpoint at `/api/ping`. |
| REQ-002 | A GET request to `/api/ping` shall return HTTP 200. |
| REQ-003 | The response shall contain the message "pong". |
| REQ-004 | The reponse shall contain a valid UTC timestamp in ISO 8601 format. |
| REQ-005 | The response shall use the application/json content type. |

### Error Handling

| ID | Requirement |
|---|---|
| REQ-006 | The system shall return HTTP 404 for an unknown endpoint. |
| REQ-007 | The system shall return HTTP 405 for an unsuuported HTTP method on an existing endpoint. |

## 3. Technical Requirements

| ID | Requirement |
|---|---|
| TECH-001 | The backend shall be implemented in Python. |
| TECH-002 | The system shall use FastAPI and Uvicorn. |
| TECH-003 | The server shall listen on TCP port 3000 by default in the documented development setup. |

### Database

| ID | Requirement |
|---|---|
| REQ-008 | The system shall store user data in a MySQL database. |
| REQ-009 | Each user shall have a unique ID. |
| REQ-010 | Each user shall be unique. |
| REQ-011 | A username shall not be null. |
| REQ-012 | User data shall persist after application restart. |
| REQ-013 | The application shall use a dedicated database acount with limited permission. |