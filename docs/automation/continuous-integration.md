# Continuous Integration (CI) for LISA

This document describes the Continuous Integration (CI) process for the LISA project, which ensures code quality and stability by automatically building, testing, and verifying every change.

## Overview

    The CI pipeline is configured using **GitLab CI/CD** and runs automatically on every push and merge request targeting the `main` branch.

    Key CI steps include:

    - **Code linting** using `mypy` (type checking) and `black` (code formatting)
    - **Security scanning** using `trivy` for dependencies and container images
    - **Unit and integration tests** executed with `pytest`
    - **Code coverage** reporting via `coverage.py`
    - **Static analysis** for Python code

## Pipeline Stages

    | Stage      | Description                                  |
    |------------|----------------------------------------------|
    | lint       | Runs code format and type checks              |
    | security   | Scans dependencies and Docker images for vulnerabilities |
    | test       | Runs all automated tests                       |
    | coverage   | Generates test coverage reports                |

## How to Run CI Locally

    Before pushing your code, you can verify it locally to avoid pipeline failures:

    1. **Install dependencies** (if not done):

        pip install -r requirements.txt

    2. **Run linters and formatters:**

        black --check .
        mypy .

    3. **Run tests with coverage:**

        pytest --cov=cyberlisa tests/

    4. **Run security scan (requires `trivy` installed):**

        trivy fs .

## Best Practices

    - Make sure all checks pass locally before pushing changes.
    - Write tests for new features or bug fixes.
    - Keep commits clean and well-documented.
    - Rebase your branch onto the latest `main` to prevent merge conflicts.

## Viewing CI Results

    - CI pipeline results and logs are available on the GitLab project's **Pipelines** page.
    - Failed stages will show detailed logs for troubleshooting.

## References

    - [GitLab CI/CD Documentation](https://docs.gitlab.com/ee/ci/)
    - [Black - Python Code Formatter](https://black.readthedocs.io/)
    - [Mypy - Static Type Checker](https://mypy.readthedocs.io/)
    - [Trivy - Vulnerability Scanner](https://aquasecurity.github.io/trivy/)
    - [Pytest](https://docs.pytest.org/en/stable/)

---

By following this CI process, we maintain high code quality and ensure that LISA stays reliable and secure.
