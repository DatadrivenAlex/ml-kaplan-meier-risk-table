import unittest

from lab import risk_table, RiskRow

class RiskTests(unittest.TestCase):
    def test_tied_events_and_censor(self):
        rows = risk_table([(4, True), (2, False), (2, True), (2, True)])
        self.assertEqual(rows, [RiskRow(2, 4, 2, 1, .5), RiskRow(4, 1, 1, 0, 0)])

    def test_all_censored(self):
        self.assertEqual([row.survival for row in risk_table([(1, False), (3, False)])], [1, 1])

    def test_time_zero(self):
        self.assertEqual(risk_table([(0, True)])[0].survival, 0)

    def test_empty(self):
        self.assertEqual(risk_table([]), [])

    def test_invalid_observation(self):
        for row in [(-1, True), (1, 1), (float('inf'), False)]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                risk_table([row])
