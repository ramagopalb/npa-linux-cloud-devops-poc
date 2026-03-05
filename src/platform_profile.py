from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class PlatformProfile:
    cloud: str
    secondary_cloud: str
    linux_distro: str
    iac_tool: str
    landing_zone: str
    iac_module_standard: str
    orchestrator: str
    auth_protocols: List[str]
    governance_controls: List[str]
    observability_stack: List[str]
    dr_tier: str


def demo_profile() -> PlatformProfile:
    return PlatformProfile(
        cloud="aws",
        secondary_cloud="gcp",
        linux_distro="rhel",
        iac_tool="terraform",
        landing_zone="multi-account-trading-platform",
        iac_module_standard="terraform-modules-v1",
        orchestrator="kubernetes",
        auth_protocols=["oauth", "saml"],
        governance_controls=["network-security-baseline", "cost-guardrails", "tagging-standard"],
        observability_stack=["grafana", "prometheus", "cloudwatch", "splunk"],
        dr_tier="tier-1",
    )


def to_release_payload(profile: PlatformProfile) -> Dict[str, object]:
    return {
        "platform": {
            "cloud": profile.cloud,
            "secondary_cloud": profile.secondary_cloud,
            "linux_distro": profile.linux_distro,
            "iac": profile.iac_tool,
            "landing_zone": profile.landing_zone,
            "iac_module_standard": profile.iac_module_standard,
            "orchestrator": profile.orchestrator,
        },
        "security": {
            "auth_protocols": profile.auth_protocols,
            "governance_controls": profile.governance_controls,
        },
        "observability": {
            "tools": profile.observability_stack,
            "alerts_required": True,
        },
        "resilience": {
            "dr_tier": profile.dr_tier,
            "incident_response_runbooks": True,
        },
    }
