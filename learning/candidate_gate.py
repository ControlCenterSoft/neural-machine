"""Offline-first candidate evaluation policy. No network or model execution."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Candidate:
    identifier: str
    digest: str
    license_verified: bool
    source_verified: bool
    quality: float
    baseline_quality: float
    latency_ms: float
    baseline_latency_ms: float
    regression_count: int
    benchmark_is_independent: bool

def assess(candidate: Candidate):
    reasons = []
    if not candidate.license_verified:
        reasons.append("license_unverified")
    if not candidate.source_verified:
        reasons.append("source_unverified")
    if not candidate.benchmark_is_independent:
        reasons.append("benchmark_not_independent")
    if candidate.regression_count:
        reasons.append("regressions")
    if not (0 <= candidate.quality <= 1 and 0 <= candidate.baseline_quality <= 1):
        reasons.append("invalid_quality")
    elif candidate.quality < candidate.baseline_quality:
        reasons.append("quality_regression")
    if candidate.latency_ms <= 0 or candidate.baseline_latency_ms <= 0:
        reasons.append("invalid_latency")
    elif candidate.latency_ms > candidate.baseline_latency_ms * 1.05:
        reasons.append("latency_regression")
    return {"eligible_for_review": not reasons, "reasons": reasons,
            "deployment_authorized": False}
