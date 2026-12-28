import unittest
from ma_model import DCFInputs, ModelInputError, ScreeningCriterion, dcf_sensitivity, screen_target, value_target


class MAModelTests(unittest.TestCase):
    def test_screening_weights_and_evidence_gate(self):
        result = screen_target([ScreeningCriterion("fit", 0.6, 4, 0.9), ScreeningCriterion("market", 0.4, 3, 0.5)])
        self.assertEqual(result["weighted_score_pct"], 72.0)
        self.assertEqual(result["evidence_coverage_pct"], 74.0)
        self.assertEqual(result["decision"], "ADVANCE_TO_DILIGENCE")

    def test_screening_rejects_bad_weights(self):
        with self.assertRaises(ModelInputError):
            screen_target([ScreeningCriterion("fit", 0.8, 4, 1)])

    def test_screening_holds_when_evidence_is_insufficient(self):
        result = screen_target([
            ScreeningCriterion("fit", 0.5, 5, 0.9),
            ScreeningCriterion("ownership", 0.5, 4, 0.2),
        ])
        self.assertEqual(result["decision"], "HOLD_FOR_EVIDENCE_OR_REASSESS")

    def test_dcf_bridge_and_terminal_value(self):
        inputs = DCFInputs([100, 110, 120], [0.2, 0.21, 0.22], [0.03]*3, [0.05]*3,
                           [0.02]*3, [2, 3, 4], [0.5, 0.7, 0.8], [1, 1, 1],
                           0.25, 0.10, 0.02, 20, 5, 2, 1)
        result = value_target(inputs)
        self.assertGreater(result["enterprise_value"], 0)
        self.assertAlmostEqual(result["equity_value"], result["enterprise_value"] - 20 + 5 - 2 - 1, places=2)
        self.assertEqual(len(result["forecast"]), 3)

    def test_dcf_sensitivity_recalculates_each_pair(self):
        inputs = DCFInputs([100, 110], [0.2, 0.21], [0.03]*2, [0.05]*2, [0.02]*2,
                           [1, 2], [0.5, 0.7], [0.5, 0.5], 0.25, 0.10, 0.02, 20, 5)
        result = dcf_sensitivity(inputs, [0.09, 0.10], [0.01, 0.02])
        self.assertEqual(len(result["rows"]), 4)
        self.assertNotEqual(result["rows"][0]["enterprise_value"], result["rows"][2]["enterprise_value"])

    def test_dcf_rejects_mismatched_forecast_arrays(self):
        inputs = DCFInputs([100, 110], [0.2], [0.03]*2, [0.05]*2, [0.02]*2,
                           [0, 0], [0, 0], [0, 0], 0.25, 0.10, 0.02, 0)
        with self.assertRaises(ModelInputError):
            value_target(inputs)

    def test_dcf_rejects_invalid_discount_spread(self):
        inputs = DCFInputs([100, 110], [0.2, 0.2], [0.03]*2, [0.05]*2, [0.02]*2,
                           [0, 0], [0, 0], [0, 0], 0.25, 0.08, 0.08, 0)
        with self.assertRaises(ModelInputError):
            value_target(inputs)


if __name__ == "__main__":
    unittest.main()
