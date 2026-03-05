# N.P.A. Linux Cloud DevOps POC

A focused POC for the N.P.A. DevOps Engineer/Linux Systems Administrator role (JS/LINUXSYS/CLOUD), demonstrating:
- AWS + GCP multi-cloud profile with Terraform standards
- Linux systems baseline (RHEL/CentOS compatible) for ops readiness
- CI/CD blueprint coverage for GitLab/GitHub/Azure DevOps style pipelines
- Governance policy checks for network/security/tagging guardrails
- Observability and resilience checks for alerting and incident readiness
- Authentication policy validation for OAuth/SAML readiness

## Features
- **Pipeline matrix engine**: Emits a normalized stage plan across 3 CI systems.
- **Infrastructure profile**: Produces multi-cloud release payload with Linux baseline and Terraform module standards.
- **Security/auth policy validator**: Verifies OAuth/SAML and governance controls.
- **Observability validator**: Checks for required metrics/logs/traces/alerts coverage.
- **Resilience validator**: Enforces DR tier and incident runbook readiness.
- **CLI demo**: One command to generate and validate an example platform profile.

## Quick Start
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -q
python -m src.main --demo
```

## Project Layout
```text
npa-linux-cloud-devops-poc/
  README.md
  requirements.txt
  src/
    main.py
    pipeline_blueprint.py
    platform_profile.py
    policy_validator.py
  tests/
    test_pipeline_blueprint.py
    test_policy_validator.py
```

## Why this aligns to the JD
- Maps directly to **Linux administration + AWS/GCP multi-cloud** requirements.
- Encodes **Terraform + automation-first DevOps delivery** patterns.
- Verifies **network/security governance controls** and tagging guardrails.
- Ensures **observability + incident readiness + DR baseline** before release.

## License
POC for job application/demo use.

