# Pipeline Health Checker

A lightweight API built using **FastAPI** and **Pydantic** to analyze pipeline execution logs and identify failures.

## Features

- Accepts pipeline logs through a POST API endpoint.
- Validates incoming requests using Pydantic.
- Detects `ERROR` and `FAILED` log entries.
- Classifies pipeline health status and severity.
- Handles invalid requests and unexpected errors using HTTP status codes.

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn

## API Endpoint

`POST /check-health`

### Request Example

```json
{
  "job_log": "INFO: Pipeline started\nERROR: Data validation failed"
}
```

## Response

Returns the pipeline status, severity, and relevant error information.

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn app.main:app --reload
```

Open the interactive API documentation:

`http://127.0.0.1:8000/docs`