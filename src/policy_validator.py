from __future__ import annotations

from typing import Dict, List


def validate_auth_policy(payload: Dict[str, object]) -> List[str]:
    issues: List[str] = []
    security = payload.get("security", {})
    protocols = {p.lower() for p in security.get("auth_protocols", [])}

    if "oauth" not in protocols:
        issues.append("OAuth support missing")
    if "saml" not in protocols:
        issues.append("SAML support missing")

    return issues


def validate_observability(payload: Dict[str, object]) -> List[str]:
    issues: List[str] = []
    obs = payload.get("observability", {})
    tools = {t.lower() for t in obs.get("tools", [])}

    needed = {"grafana", "prometheus"}
    missing = needed.difference(tools)
    if missing:
        issues.append(f"Missing core observability tools: {sorted(missing)}")

    if not obs.get("alerts_required", False):
        issues.append("Alerts requirement must be enabled")

    return issues


def validate_platform_governance(payload: Dict[str, object]) -> List[str]:
    issues: List[str] = []
    platform = payload.get("platform", {})
    security = payload.get("security", {})

    if platform.get("cloud", "").lower() != "aws":
        issues.append("Primary cloud must be AWS")
    if platform.get("secondary_cloud", "").lower() != "gcp":
        issues.append("Secondary cloud must be GCP")
    if platform.get("linux_distro", "").lower() not in {"rhel", "centos", "rocky"}:
        issues.append("Linux distro baseline must be RHEL/CentOS-compatible")
    if platform.get("iac", "").lower() != "terraform":
        issues.append("IaC tool must be Terraform")
    if not platform.get("landing_zone"):
        issues.append("Landing zone definition missing")
    if not platform.get("iac_module_standard"):
        issues.append("Terraform module standard missing")

    controls = {c.lower() for c in security.get("governance_controls", [])}
    needed = {"network-security-baseline", "tagging-standard"}
    missing = needed.difference(controls)
    if missing:
        issues.append(f"Missing governance controls: {sorted(missing)}")

    return issues


def validate_resilience(payload: Dict[str, object]) -> List[str]:
    issues: List[str] = []
    resilience = payload.get("resilience", {})
    if not resilience.get("dr_tier"):
        issues.append("DR tier is not defined")
    if not resilience.get("incident_response_runbooks", False):
        issues.append("Incident response runbooks must be enabled")
    return issues


def validate_release_payload(payload: Dict[str, object]) -> List[str]:
    issues = []
    issues.extend(validate_auth_policy(payload))
    issues.extend(validate_observability(payload))
    issues.extend(validate_platform_governance(payload))
    issues.extend(validate_resilience(payload))
    return issues
