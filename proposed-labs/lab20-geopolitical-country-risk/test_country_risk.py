import unittest
from country_risk import RiskDimension, RiskModelInputError, Scenario, assess_country_risk, validate_scenarios


class CountryRiskTests(unittest.TestCase):
    def test_residual_risk_and_coverage(self):
        dimensions = [
            RiskDimension("political", 0.6, 4, 5, 0.25, 0.8, 4, 4),
            RiskDimension("currency", 0.4, 3, 4, 0.5, 0.5, 3, 3),
        ]
        result = assess_country_risk(dimensions)
        self.assertAlmostEqual(result["weighted_inherent_score_1_25"], 16.8)
        self.assertAlmostEqual(result["weighted_residual_score_1_25"], 11.4)
        self.assertEqual(result["evidence_coverage_pct"], 68.0)
        self.assertEqual(result["evidence_status"], "PROVISIONAL_INSUFFICIENT_EVIDENCE")

    def test_sufficient_evidence_is_screening_grade(self):
        dimensions = [RiskDimension("political", 1.0, 3, 3, 0.3, 0.9, 3, 3)]
        self.assertEqual(assess_country_risk(dimensions)["evidence_status"], "ADEQUATE_FOR_SCREENING")

    def test_rejects_fractional_ordinal_ratings(self):
        with self.assertRaises(RiskModelInputError):
            assess_country_risk([RiskDimension("political", 1.0, 3.5, 3, 0.3, 0.9, 3, 3)])

    def test_rejects_duplicate_dimensions(self):
        dimensions = [
            RiskDimension("political", 0.5, 3, 3, 0.3, 0.9, 3, 3),
            RiskDimension("political", 0.5, 4, 4, 0.3, 0.9, 3, 3),
        ]
        with self.assertRaises(RiskModelInputError):
            assess_country_risk(dimensions)

    def test_requires_weights_sum_one(self):
        with self.assertRaises(RiskModelInputError):
            assess_country_risk([RiskDimension("political", 0.5, 4, 4, 0.2, 0.8, 3, 3)])

    def test_rejects_duplicate_scenarios(self):
        duplicate = [
            Scenario("Baseline", 12, ("driver",), ("trigger",), ("impact",), ("response",), 0.5)
        ] * 3
        with self.assertRaises(RiskModelInputError):
            validate_scenarios(duplicate)

    def test_requires_three_scenarios_and_preserves_no_probability(self):
        scenarios = [
            Scenario(name, 12, ("driver",), ("indicator",), ("impact",), ("response",), 0.6)
            for name in ("Baseline", "Adverse", "Severe")
        ]
        result = validate_scenarios(scenarios)
        self.assertFalse(result["probability_weighting"])
        with self.assertRaises(RiskModelInputError):
            validate_scenarios(scenarios[:2])


if __name__ == "__main__":
    unittest.main()
