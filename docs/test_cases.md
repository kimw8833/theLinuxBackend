# Test Case Specification

## 1. Test Environment

- Operating System: Linux
- Server: Uvicorn
- Framework: FastAPI
- Protocol: HTTP
- Host: 127.0.0.1
- Port: 3000
- Base URL: http://127.0.0.1:3000

## 2. Precondition

- Python virtual environment is activated. 
- Required dependencies are installed. 
- The backend server is running.

## 3. API Test Cases

| Test ID | Requirment | Test Description | Expected Result |
|---|---|---|---|
| TC-001 | REQ-001, REQ-02 | GET /api/ping | HTTP 200 |
| TC-002 | REQ-003 | Verify response message | "pong" |
| TC-003 | REQ-004 | Verify timestamp | Valid ISO 8601 UTC timestamp |
| TC-004 | REQ-005 | Verify Content-Type | application/json |
| TC-005 | REQ-006 | GET /api/unknown | HTTP 404 |
| TC-006 | REQ-007 | POST /api/ping | HTTP 405 |

## 4. Connectivity Test Cases

| Test ID | Test Description | Expected Result |
|---|---|---|
| TC-007 | Send a request while the server is stopped and no other service listen on port 3000 | Connection failure |

## 5. Test Execution

Tests will initially be executed manually using curl.
Automated tests will later be implemented using Python, pytest, and requests.

## 6. Automated Test Traceability

| Test ID | Automated Test | Test Type |
|---|---|---|
| TC-001 | test_ping_status_code | Positive |
| TC-002 | test_ping_message | Positive |
| TC-003 | test_ping_timestamp | Positive |
| TC-004 | test_ping_content_type | Positive |
| TC-005 | test_unknown_endpoint | Negative |
| TC-006 | test_unsupported_method | Negative |
| TC-007 | Not automated yet | Connectivity |

## 7. Running Automated Tests

Start the backend server:

    uvicorn main:app --host 127.0.0.1 --port 3000

Run the tests in a separate terminal:

    python -m pytest -v

The API tests communicate with the running server through real HTTP connections.

## 8. Database Test Cases

| Test ID | Requirement | Test Description | Expected Result |
|---|---|---|---|
| TC-008 | REQ-008 | Inser and retrieve a user | User data is stored and retrieved |
| TC-009 | REQ-009 | Insert users and verify IDs | Each user has a unique ID |
| TC-010 | REQ-010 | Insert dublicate usernames | Database rejects duplicate |
| TC-011 | REQ-011 | Insert a NULL username | Database rejects NULL |
| TC-012 | REQ-012 | Restart application and retrieve stored data | Data remains available |
| TC-013 | REQ-013 | Verify application account permissions | Only required privilages are granted |
| TC-014 | REQ-008 | Update an existing user | User data is updated |
| TC-015 | REQ-008 | Delete an existing user | User data is removed |

Database tests are initially performed manually using the MySQL command-line client. 

Application persistence and integration tests will be performed after connecting API to the database.