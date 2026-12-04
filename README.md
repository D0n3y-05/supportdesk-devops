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
- Application development and AWS deployment have not started.