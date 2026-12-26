# Placement ZTCG Internship - Security Lab

A practical DevSecOps security lab demonstrating repository
hardening, secret detection, vulnerability disclosure and
synthetic SIEM telemetry generation.

## Features

- Git hygiene using .gitignore
- Secret scanning using Gitleaks
- Local pre-commit security checks
- Automated GitHub Actions scanning
- Coordinated vulnerability disclosure policy
- Deterministic synthetic security log generator
- Authentication and API security event simulation
- IDOR and brute-force telemetry

## Requirements

- Python 3
- Git
- Gitleaks 8.24.2
- pre-commit

## Setup

Clone the repository:

    git clone <YOUR_REPOSITORY_URL>
    cd placement-ztcg-internship

Install pre-commit:

    pipx install pre-commit

Install Gitleaks separately using its official installation
instructions.

Install the Git hook:

    pre-commit install

## Secret Scanning

Scan repository history:

    gitleaks detect --source . --config .gitleaks.toml --redact

Check staged changes:

    gitleaks protect --staged --verbose --redact

Run pre-commit:

    pre-commit run --all-files

## Synthetic SIEM Log Generation

Generate default events:

    python3 scripts/generate_security_logs.py

Generate with a custom seed:

    python3 scripts/generate_security_logs.py --seed 99

Generate 100 baseline iterations:

    python3 scripts/generate_security_logs.py --baseline 100

Specify output:

    python3 scripts/generate_security_logs.py \
      --output logs/custom_events.jsonl

## Verify Reproducibility

    python3 scripts/generate_security_logs.py \
      --output /tmp/run1.jsonl --seed 42

    python3 scripts/generate_security_logs.py \
      --output /tmp/run2.jsonl --seed 42

    sha256sum /tmp/run1.jsonl /tmp/run2.jsonl

Identical seeds produce identical output.

## Simulated Security Events

| Event | Description |
|---|---|
| auth_success | Successful login |
| auth_failure | Failed authentication |
| idor_probe | Cross-user resource access attempt |
| api_request | Normal API activity |
| rate_limit_exceeded | Excessive API requests |
| unauthorized_access | Access without authentication |

All telemetry is synthetic and does not interact with
real infrastructure.

## Security Policy

See [SECURITY.md](SECURITY.md).

## Branch Protection Recommendations

Protect the main branch with:

- Require pull requests before merging.
- Require at least one approval where possible.
- Require secret-scanning status checks.
- Block force pushes.
- Prevent branch deletion.
- Require conversation resolution.

## Project Scope

Educational DevSecOps and security engineering lab.

No real credentials, production logs or third-party
infrastructure are used.