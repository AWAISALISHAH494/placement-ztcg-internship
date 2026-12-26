# Security Policy

## Supported Versions

This repository is an internship Security Lab project.

Security fixes and vulnerability reports are accepted for the latest version on the `main` branch.

| Version | Supported |
|---|---|
| Latest (`main`) | Yes |
| Older revisions | No |

## Reporting a Vulnerability

If you discover a security vulnerability:

1. Do not publicly disclose the vulnerability before coordination.
2. Use GitHub's Private Vulnerability Reporting feature if enabled.
3. Alternatively, contact the repository maintainer through GitHub.
4. Include a clear description, reproduction steps, potential impact, and supporting evidence.
5. Do not include real credentials, personal information, or sensitive production data in reports.

## Scope

The following areas are in scope:

- Secret-scanning configuration.
- Repository security and Git hygiene.
- GitHub Actions workflows.
- Synthetic security telemetry generator.
- Documentation and configuration vulnerabilities.

### Out of Scope

- Attacks against third-party infrastructure.
- Unauthorized access to external systems.
- Denial-of-service testing.
- Social engineering.
- Real-world credential theft.
- Testing systems without explicit authorization.

All testing must remain within this isolated Security Lab environment.

## Response Service-Level Targets

| Activity | Target |
|---|---|
| Initial acknowledgement | 3 business days |
| Initial triage | 5 business days |
| Critical vulnerability remediation | 7 calendar days |
| High vulnerability remediation | 14 calendar days |
| Medium vulnerability remediation | 30 calendar days |
| Low vulnerability remediation | 90 calendar days |

These are target timelines, not guaranteed response commitments.

## Coordinated Disclosure

The repository maintainer will:

1. Acknowledge the report.
2. Validate and assess the vulnerability.
3. Determine severity and impact.
4. Develop and test an appropriate fix.
5. Coordinate disclosure with the reporter.
6. Publish an advisory after remediation and coordination.

Please allow reasonable time for remediation before public disclosure.

## Security Best Practices

- Never commit real API keys, passwords, or access tokens.
- Never upload private SSH keys or certificates.
- Use synthetic credentials for testing.
- Run Gitleaks before pushing changes.
- Review GitHub Actions security findings.
- Keep dependencies and security tools updated.

---

**Project:** placement-ztcg-internship

**Purpose:** Educational DevSecOps and Security Engineering Lab.

**Maintainer:** Repository owner.