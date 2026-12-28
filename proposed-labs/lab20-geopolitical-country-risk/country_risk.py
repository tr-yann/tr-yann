"""Evidence-aware country-risk and scenario decision-support model.

Scores structure analyst judgement; they are not forecasts, sanctions clearance,
legal opinions or deterministic predictions about a company or individual.
"""
from __future__ import annotations
from dataclasses import dataclass
from math import isfinite
from typing import Sequence


class RiskModelInputError(ValueError):
    pass


@dataclass(frozen=True)
class RiskDimension:
    name: str
    weight: float
    inherent_likelihood: int
    impact: int
    control_effectiveness: float
    evidence_confidence: float
    velocity: int
    reversibility: int


def assess_country_risk(dimensions: Sequence[RiskDimension]) -> dict:
    if not dimensions:
        raise RiskModelInputError("at least one risk dimension is required")
    names = [d.name.strip() for d in dimensions]
    if any(not n for n in names) or len(set(names)) != len(names):
        raise RiskModelInputError("dimension names must be non-empty and unique")
    for dimension in dimensions:
        if not isfinite(dimension.weight) or dimension.weight < 0:
            raise RiskModelInputError("weights must be finite and non-negative")
    if abs(sum(d.weight for d in dimensions) - 1.0) > 1e-8:
        raise RiskModelInputError("dimension weights must sum to 1.0")
    rows = []
    weighted_inherent = weighted_residual = coverage = 0.0
    for dimension in dimensions:
        if not all(isinstance(value, int) and not isinstance(value, bool) for value in
                   (dimension.inherent_likelihood, dimension.impact, dimension.velocity, dimension.reversibility)):
            raise RiskModelInputError("likelihood, impact, velocity and reversibility must be integers")
        if not 1 <= dimension.inherent_likelihood <= 5 or not 1 <= dimension.impact <= 5:
            raise RiskModelInputError("likelihood and impact must be integers from 1 to 5")
        if not 1 <= dimension.velocity <= 5 or not 1 <= dimension.reversibility <= 5:
            raise RiskModelInputError("velocity and reversibility must be integers from 1 to 5")
        if not 0 <= dimension.control_effectiveness <= 1 or not 0 <= dimension.evidence_confidence <= 1:
            raise RiskModelInputError("control effectiveness and evidence confidence must be 0..1")
        inherent = dimension.inherent_likelihood * dimension.impact
        residual = inherent * (1 - dimension.control_effectiveness)
        weighted_inherent += dimension.weight * inherent
        weighted_residual += dimension.weight * residual
        coverage += dimension.weight * dimension.evidence_confidence
        rows.append({
            "name": dimension.name,
            "inherent_score_1_25": round(inherent, 2),
            "residual_score_1_25": round(residual, 2),
            "velocity_1_5": dimension.velocity,
            "reversibility_1_5": dimension.reversibility,
            "evidence_confidence_pct": round(dimension.evidence_confidence * 100, 1),
        })
    score_pct = weighted_residual / 25 * 100
    band = "LOW" if score_pct < 20 else "MODERATE" if score_pct < 40 else "ELEVATED" if score_pct < 60 else "HIGH" if score_pct < 80 else "SEVERE"
    return {
        "weighted_inherent_score_1_25": round(weighted_inherent, 2),
        "weighted_residual_score_1_25": round(weighted_residual, 2),
        "residual_risk_pct": round(score_pct, 2),
        "risk_band": band,
        "evidence_coverage_pct": round(coverage * 100, 2),
        "evidence_status": "ADEQUATE_FOR_SCREENING" if coverage >= 0.7 else "PROVISIONAL_INSUFFICIENT_EVIDENCE",
        "dimensions": rows,
        "decision_rule": "If evidence coverage is below 70%, treat the band as provisional and do not use it as a sole approval basis.",
        "limitations": [
            "Ordinal ratings are analyst judgements, not calibrated probabilities.",
            "Country-level indicators do not establish firm-, site- or person-level exposure.",
            "Sanctions, export controls and legal restrictions require current authoritative screening and qualified review.",
        ],
    }


@dataclass(frozen=True)
class Scenario:
    name: str
    time_horizon_months: int
    drivers: tuple[str, ...]
    trigger_indicators: tuple[str, ...]
    business_impacts: tuple[str, ...]
    response_options: tuple[str, ...]
    analyst_confidence: float


def validate_scenarios(scenarios: Sequence[Scenario]) -> dict:
    if len(scenarios) < 3:
        raise RiskModelInputError("at least three distinct scenarios are required")
    names = [scenario.name.strip().casefold() for scenario in scenarios]
    if any(not name for name in names) or len(set(names)) != len(names):
        raise RiskModelInputError("scenario names must be non-empty and unique")
    result = []
    for scenario in scenarios:
        if scenario.time_horizon_months <= 0 or not 0 <= scenario.analyst_confidence <= 1:
            raise RiskModelInputError("scenario horizon must be positive and confidence 0..1")
        for field in (scenario.drivers, scenario.trigger_indicators,
                      scenario.business_impacts, scenario.response_options):
            if not field or any(not item.strip() for item in field):
                raise RiskModelInputError("each scenario requires non-empty drivers, triggers, impacts and response options")
        result.append({
            "name": scenario.name,
            "time_horizon_months": scenario.time_horizon_months,
            "drivers": list(scenario.drivers),
            "trigger_indicators": list(scenario.trigger_indicators),
            "business_impacts": list(scenario.business_impacts),
            "response_options": list(scenario.response_options),
            "analyst_confidence_pct": round(scenario.analyst_confidence * 100, 1),
        })
    return {
        "scenarios": result,
        "probability_weighting": False,
        "note": "Scenarios are internally coherent alternatives, not mutually exclusive forecasts; no probability is inferred.",
    }
