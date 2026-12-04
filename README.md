# SupportDesk DevOps

A simulated workplace project: building, deploying, and operating
an IT support-ticket service on AWS.

## Business problem

An internal IT support team tracks employee requests in spreadsheets.
They need a central place to view outstanding requests and track progress.

## Application requirements

- Create a ticket with a title and description.
- View existing tickets.
- Change a ticket's status: Open, In Progress, or Resolved.
- Preserve tickets when the application restarts.

## Planned engineering goals

- Package and run the application using Docker.
- Provision AWS infrastructure using Terraform.
- Automate checks and deployment using GitHub Actions.
- Collect logs and monitor service health.
- Practise deployment rollback and data recovery.
- Document decisions, troubleshooting, and operating procedures.

These are planned goals, not completed features.

## Constraints

- Target AWS spending: no more than £10 per month.
- Review estimated costs before creating AWS resources.
- Use synthetic ticket data only.
- Keep credentials and secrets out of Git.
- This is a learning environment, not a production service.

## Current progress

- Verified Git, VS Code, and Docker installation.
- Successfully downloaded and ran a test container.
- Cloned the GitHub repository locally.
- Implemented GET /health and manually verified its HTTP 200 JSON response
- Verified that an undefined route returns HTTP 404.
- AWS deployment has not started.


## Run locally — Windows with Git Bash

Prerequisites: Python 3.11 and Git.

From the repository's root directory, create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/Scripts/activate
```

Install the recorded dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the local development server:

```bash
python -m flask --app app run --host 127.0.0.1 --port 5000
```

Keep that terminal open. In a second terminal, check the health endpoint:

```bash
curl -i http://127.0.0.1:5000/health
```

Expected: HTTP 200 with the JSON body `{"status":"ok"}`.

Check an undefined route:

```bash
curl -i http://127.0.0.1:5000/does-not-exist
```

Expected: HTTP 404.

The health endpoint checks application responsiveness only.
It does not verify database connectivity or ticket functionality.

Stop the server with Ctrl+C in its terminal.
This development server is for local testing only.


## Automated tests

From the repository root, with the virtual environment activated,
install the development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run the tests:

```bash
python -m pytest -v
```

The tests verify that GET /health:

- Returns HTTP 200.
- Returns the JSON body {"status": "ok"}.

Flask's test client runs requests inside Python, so a running server
is not required. These tests do not verify network connectivity.

During local validation, temporarily changing the expected status
to 503 caused the status test to fail. Restoring the expectation
to 200 returned the suite to two passing tests.


