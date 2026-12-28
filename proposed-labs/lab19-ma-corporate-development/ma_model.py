"""Deterministic M&A screening and DCF decision-support model.

Illustrative only: outputs depend on user-supplied assumptions and are not
transaction, accounting, tax, legal or investment advice.
"""
from __future__ import annotations
from dataclasses import dataclass, replace
from math import isfinite
from typing import Sequence


class ModelInputError(ValueError):
    pass


def _finite(name: str, value: float, *, minimum: float | None = None) -> None:
    if not isfinite(value):
        raise ModelInputError(f"{name} must be finite")
    if minimum is not None and value < minimum:
        raise ModelInputError(f"{name} must be >= {minimum}")


@dataclass(frozen=True)
class ScreeningCriterion:
    name: str
    weight: float
    score: float
    evidence_confidence: float


def screen_target(criteria: Sequence[ScreeningCriterion]) -> dict:
    if not criteria:
        raise ModelInputError("at least one screening criterion is required")
    names = [c.name.strip() for c in criteria]
    if any(not n for n in names) or len(set(names)) != len(names):
        raise ModelInputError("criterion names must be non-empty and unique")
    for c in criteria:
        _finite("weight", c.weight, minimum=0)
        _finite("score", c.score, minimum=0)
        _finite("evidence_confidence", c.evidence_confidence, minimum=0)
        if c.score > 5 or c.evidence_confidence > 1:
            raise ModelInputError("score must be <= 5 and confidence <= 1")
    if abs(sum(c.weight for c in criteria) - 1.0) > 1e-8:
        raise ModelInputError("criterion weights must sum to 1.0")
    weighted_score = sum(c.weight * c.score / 5 * 100 for c in criteria)
    evidence_coverage = sum(c.weight * c.evidence_confidence for c in criteria) * 100
    return {
        "weighted_score_pct": round(weighted_score, 2),
        "evidence_coverage_pct": round(evidence_coverage, 2),
        "confidence_adjusted_score_pct": round(weighted_score * evidence_coverage / 100, 2),
        "decision": "ADVANCE_TO_DILIGENCE" if evidence_coverage >= 70 and weighted_score >= 65 else "HOLD_FOR_EVIDENCE_OR_REASSESS",
        "limitations": ["Screening output is not an acquisition recommendation.", "Mandatory legal, integrity, sanctions and regulatory gates override the score."],
    }


@dataclass(frozen=True)
class DCFInputs:
    revenue: Sequence[float]
    ebitda_margin: Sequence[float]
    da_pct_revenue: Sequence[float]
    capex_pct_revenue: Sequence[float]
    nwc_investment_pct_revenue: Sequence[float]
    synergy_run_rate: Sequence[float]
    synergy_realisation: Sequence[float]
    integration_costs: Sequence[float]
    tax_rate: float
    wacc: float
    terminal_growth: float
    gross_debt: float
    cash: float = 0.0
    debt_like_items: float = 0.0
    working_capital_shortfall: float = 0.0


def value_target(inputs: DCFInputs) -> dict:
    arrays = [inputs.revenue, inputs.ebitda_margin, inputs.da_pct_revenue,
              inputs.capex_pct_revenue, inputs.nwc_investment_pct_revenue,
              inputs.synergy_run_rate, inputs.synergy_realisation, inputs.integration_costs]
    n = len(inputs.revenue)
    if n < 2 or any(len(a) != n for a in arrays):
        raise ModelInputError("all forecast arrays must have the same length of at least two")
    for name, value in (("tax_rate", inputs.tax_rate), ("wacc", inputs.wacc),
                        ("terminal_growth", inputs.terminal_growth)):
        _finite(name, value, minimum=0)
    if inputs.tax_rate >= 1 or inputs.wacc <= inputs.terminal_growth or inputs.wacc >= 1:
        raise ModelInputError("require tax_rate < 1 and 0 <= terminal_growth < wacc < 1")
    for name, value in (("gross_debt", inputs.gross_debt), ("cash", inputs.cash),
                        ("debt_like_items", inputs.debt_like_items),
                        ("working_capital_shortfall", inputs.working_capital_shortfall)):
        _finite(name, value)
        if value < 0:
            raise ModelInputError(f"{name} must be non-negative")
    forecast_rows = []
    previous_revenue = None
    for i in range(n):
        revenue = inputs.revenue[i]
        margin = inputs.ebitda_margin[i]
        da_pct = inputs.da_pct_revenue[i]
        capex_pct = inputs.capex_pct_revenue[i]
        nwc_pct = inputs.nwc_investment_pct_revenue[i]
        synergy = inputs.synergy_run_rate[i]
        realisation = inputs.synergy_realisation[i]
        integration = inputs.integration_costs[i]
        for name, val in (("revenue", revenue), ("margin", margin), ("D&A %", da_pct),
                          ("capex %", capex_pct), ("NWC investment %", nwc_pct),
                          ("synergy", synergy), ("synergy realisation", realisation),
                          ("integration costs", integration)):
            _finite(name, val, minimum=0)
        if margin > 1 or da_pct > 1 or capex_pct > 1 or nwc_pct > 1 or realisation > 1:
            raise ModelInputError("margins and percentages must be between 0 and 1")
        ebitda = revenue * margin
        da = revenue * da_pct
        ebit = ebitda - da
        cash_tax = max(0.0, ebit * inputs.tax_rate)
        capex = revenue * capex_pct
        delta_nwc = revenue * nwc_pct if previous_revenue is None else (revenue - previous_revenue) * nwc_pct
        realised_synergy = synergy * realisation
        free_cash_flow = ebit - cash_tax + da - capex - delta_nwc + realised_synergy * (1-inputs.tax_rate) - integration
        discount_period = i + 1
        present_value = free_cash_flow / ((1 + inputs.wacc) ** discount_period)
        forecast_rows.append({"year": discount_period, "revenue": round(revenue,2), "ebitda": round(ebitda,2),
                              "ebit": round(ebit,2), "cash_tax": round(cash_tax,2), "capex": round(capex,2),
                              "change_in_nwc": round(delta_nwc,2), "realised_synergy": round(realised_synergy,2),
                              "integration_costs": round(integration,2), "free_cash_flow": round(free_cash_flow,2),
                              "present_value": round(present_value,2)})
        previous_revenue = revenue
    terminal_fcf = forecast_rows[-1]["free_cash_flow"] * (1 + inputs.terminal_growth)
    terminal_value = terminal_fcf / (inputs.wacc - inputs.terminal_growth)
    pv_terminal = terminal_value / ((1 + inputs.wacc) ** n)
    pv_forecast = sum(row["present_value"] for row in forecast_rows)
    enterprise_value = pv_forecast + pv_terminal
    equity_value = enterprise_value - inputs.gross_debt + inputs.cash - inputs.debt_like_items - inputs.working_capital_shortfall
    return {
        "enterprise_value": round(enterprise_value, 2),
        "equity_value": round(equity_value, 2),
        "present_value_explicit_forecast": round(pv_forecast, 2),
        "terminal_value": round(terminal_value, 2),
        "present_value_terminal_value": round(pv_terminal, 2),
        "terminal_value_share_pct": round(pv_terminal / enterprise_value * 100, 2) if enterprise_value else None,
        "enterprise_to_equity_bridge": {"gross_debt": -inputs.gross_debt, "cash": inputs.cash,
            "debt_like_items": -inputs.debt_like_items, "working_capital_shortfall": -inputs.working_capital_shortfall},
        "forecast": forecast_rows,
        "limitations": ["Illustrative DCF; all forecasts and assumptions require independent support.",
            "No market comparables, control premium, financing structure, tax structuring or purchase-accounting analysis is included.",
            "Synergy realisation and integration costs are explicit assumptions; avoid double counting in standalone forecasts.",
            "Negative or highly terminal-value-dependent outcomes require specialist review."],
    }


def dcf_sensitivity(inputs: DCFInputs, wacc_values: Sequence[float], terminal_growth_values: Sequence[float]) -> dict:
    """Return a deterministic enterprise-value sensitivity grid for WACC and terminal growth."""
    if not wacc_values or not terminal_growth_values:
        raise ModelInputError("at least one WACC and one terminal-growth value are required")
    rows = []
    for wacc in wacc_values:
        for growth in terminal_growth_values:
            _finite("sensitivity WACC", wacc, minimum=0)
            _finite("sensitivity terminal growth", growth, minimum=0)
            if wacc <= growth or wacc >= 1:
                raise ModelInputError("each sensitivity point must satisfy 0 <= growth < WACC < 1")
            result = value_target(replace(inputs, wacc=wacc, terminal_growth=growth))
            rows.append({"wacc": wacc, "terminal_growth": growth,
                         "enterprise_value": result["enterprise_value"],
                         "equity_value": result["equity_value"]})
    return {"rows": rows, "method": "Recalculate the full DCF at each WACC / terminal-growth pair.",
            "limitations": ["Sensitivity is conditional on the supplied forecast and all other assumptions.",
                            "It is not a probability distribution or valuation confidence interval."]}
