
# Business Process Automation & Validation System

A Python-based business automation application that processes orders using configurable business rules, automatically populates dependent fields, validates inputs, and stores processed records.


## Advanced Features

- Persistent performance metrics using SQLite.
- Application logging for successful and failed orders.
- Backend validation and error handling.
- REST API testing using FastAPI TestClient.
- Browser automation using Playwright.
- Automated database and business logic testing.

## Performance Benchmark

The rules engine was benchmarked with 1,000 in-memory orders.

- Successful operations: 1,000
- Failed operations: 0
- Execution time: approximately 0.0018 seconds in the recorded run.

Note: This benchmark measures the in-memory rules engine, not complete API or database throughput.

## Test Coverage

22 automated tests passing across:
- Business logic
- Browser automation
- Database operations
- REST API endpoints


## Technology Stack

- Python
- FastAPI
- SQLite
- HTML, CSS, JavaScript
- Playwright
- Pytest
- Git and GitHub

## Project Structure

app/
- engine.py
- rules.json
- validator.py
- database.py
- main.py
- metrics.py
- benchmark.py
- index.html
- dashboard.html

tests/
- test_engine.py
- test_database.py
- test_ui.py

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Install Playwright browser:

   python -m playwright install chromium

## Run Application

uvicorn app.main:app --reload

Order Form: http://127.0.0.1:8000/form

Dashboard: http://127.0.0.1:8000/dashboard

API Documentation: http://127.0.0.1:8000/docs

## Run Tests

python -m pytest -v

## Performance Benchmark

python -m app.benchmark

## Testing

| Component | Tests |
|---|---:|
| Business Logic | 10 |
| Browser Automation (Playwright) | 4 |
| Database (SQLite) | 3 |
| API Testing (FastAPI) | 5 |
| Total | 22 |

All 22 automated tests passing.



## System Architecture

```mermaid
flowchart TD
    A[User] --> B[HTML Order Form]
    B --> C[FastAPI Backend]
    C --> D[Input Validator]
    D --> E[Python Rules Engine]
    E --> F[Rules JSON]
    E --> G[Processed Order]
    G --> H[SQLite Database]
    C --> I[Persistent Performance Metrics]
    C --> J[Application Logging]
    H --> K[Business Dashboard]
    I --> K

    L[Playwright] --> B
    M[Pytest] --> C
    M --> E
    M --> H
```


- Total: 17 passing tests

## Purpose

Demonstrates business process automation, rule-based processing, software testing, database management, debugging, and performance measurement.
