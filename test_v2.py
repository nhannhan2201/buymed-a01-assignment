import unittest

from starter import solve as solve_v1
from starter_v2 import solve as solve_v2


REGRESSION_CASES = [
    {'id': 'A', 'subtotal': 420000, 'shipping': 30000},
    {'id': 'B', 'subtotal': 420001, 'shipping': 30000},
    {'id': 'C', 'subtotal': 500000, 'shipping': 30000},
    {'id': 'D', 'subtotal': 1000000, 'shipping': 30000},
    {'id': 'E', 'subtotal': 929999, 'shipping': 30000},
    {'id': 'F', 'subtotal': 930000, 'shipping': 30000},
    {'id': 'G', 'subtotal': 0, 'shipping': 30000},
]


class TestSolveV2Regression(unittest.TestCase):
    def test_eligible_equal_subtotal_matches_v1(self):
        for case in REGRESSION_CASES:
            with self.subTest(case=case):
                v1_result = solve_v1(case)
                v2_result = solve_v2(dict(case, eligible=case['subtotal']))
                self.assertEqual(v2_result, v1_result)

    def test_sample_v2_rows_match_sample_v1_behavior(self):
        sample_v2_rows = [
            {'subtotal': 0, 'shipping': 30000, 'eligible': 0, 'id': 'S1'},
            {'subtotal': 1, 'shipping': 30000, 'eligible': 1, 'id': 'S2'},
            {'subtotal': 419999, 'shipping': 30000, 'eligible': 419999, 'id': 'S3'},
        ]
        for row in sample_v2_rows:
            with self.subTest(row=row):
                v1_input = {'id': row['id'], 'subtotal': row['subtotal'], 'shipping': row['shipping']}
                self.assertEqual(solve_v2(row), solve_v1(v1_input))


class TestSolveV2EligibleBehavior(unittest.TestCase):
    def test_eligible_below_threshold_no_discount_even_if_subtotal_above(self):
        result = solve_v2({'id': 'P', 'subtotal': 600000, 'eligible': 300000, 'shipping': 30000})
        self.assertEqual(result['automatic_discount'], 0)
        self.assertEqual(result['shipping'], 30000)
        self.assertEqual(result['total'], 630000)

    def test_eligible_above_threshold_discount_not_capped(self):
        result = solve_v2({'id': 'Q', 'subtotal': 1000000, 'eligible': 500000, 'shipping': 30000})
        self.assertEqual(result['automatic_discount'], 45000)
        self.assertEqual(result['shipping'], 0)  # free shipping still based on full subtotal
        self.assertEqual(result['total'], 955000)

    def test_eligible_zero_no_discount(self):
        result = solve_v2({'id': 'R', 'subtotal': 500000, 'eligible': 0, 'shipping': 30000})
        self.assertEqual(result['automatic_discount'], 0)
        self.assertEqual(result['total'], 530000)

    def test_eligible_capped_discount(self):
        result = solve_v2({'id': 'S', 'subtotal': 2000000, 'eligible': 2000000, 'shipping': 30000})
        self.assertEqual(result['automatic_discount'], 70000)
        self.assertEqual(result['shipping'], 0)
        self.assertEqual(result['total'], 1930000)


class TestSolveV2InvalidEligible(unittest.TestCase):
    def test_eligible_greater_than_subtotal(self):
        result = solve_v2({'id': 'T', 'subtotal': 100000, 'eligible': 100001, 'shipping': 30000})
        self.assertEqual(result, {'id': 'T', 'error': 'INVALID_INPUT'})

    def test_eligible_negative(self):
        result = solve_v2({'id': 'U', 'subtotal': 100000, 'eligible': -1, 'shipping': 30000})
        self.assertEqual(result, {'id': 'U', 'error': 'INVALID_INPUT'})

    def test_eligible_boolean(self):
        result = solve_v2({'id': 'V', 'subtotal': 100000, 'eligible': True, 'shipping': 30000})
        self.assertEqual(result, {'id': 'V', 'error': 'INVALID_INPUT'})

    def test_eligible_string(self):
        result = solve_v2({'id': 'W', 'subtotal': 100000, 'eligible': '50000', 'shipping': 30000})
        self.assertEqual(result, {'id': 'W', 'error': 'INVALID_INPUT'})

    def test_eligible_null(self):
        result = solve_v2({'id': 'X', 'subtotal': 100000, 'eligible': None, 'shipping': 30000})
        self.assertEqual(result, {'id': 'X', 'error': 'INVALID_INPUT'})

    def test_eligible_float(self):
        result = solve_v2({'id': 'Y', 'subtotal': 100000, 'eligible': 50000.5, 'shipping': 30000})
        self.assertEqual(result, {'id': 'Y', 'error': 'INVALID_INPUT'})

    def test_subtotal_invalid_short_circuits_before_eligible_check(self):
        result = solve_v2({'id': 'Z', 'subtotal': -1, 'eligible': 0, 'shipping': 30000})
        self.assertEqual(result, {'id': 'Z', 'error': 'INVALID_INPUT'})


if __name__ == '__main__':
    unittest.main()
