import unittest

from starter import solve


class TestSolveV1(unittest.TestCase):
    def test_no_discount_no_free_shipping(self):
        result = solve({'id': 'A', 'subtotal': 420000, 'shipping': 30000})
        self.assertEqual(result, {
            'id': 'A', 'automatic_discount': 0, 'voucher_discount': 0,
            'shipping': 30000, 'total': 450000,
        })

    def test_discount_just_above_threshold(self):
        result = solve({'id': 'B', 'subtotal': 420001, 'shipping': 30000})
        self.assertEqual(result['automatic_discount'], 37800)
        self.assertEqual(result['total'], 420001 - 37800 + 30000)

    def test_discount_not_capped(self):
        result = solve({'id': 'C', 'subtotal': 500000, 'shipping': 30000})
        self.assertEqual(result['automatic_discount'], 45000)
        self.assertEqual(result['total'], 485000)

    def test_discount_capped(self):
        result = solve({'id': 'D', 'subtotal': 1000000, 'shipping': 30000})
        self.assertEqual(result['automatic_discount'], 70000)

    def test_free_shipping_boundary(self):
        below = solve({'id': 'E', 'subtotal': 929999, 'shipping': 30000})
        self.assertEqual(below['shipping'], 30000)

        at_threshold = solve({'id': 'F', 'subtotal': 930000, 'shipping': 30000})
        self.assertEqual(at_threshold['shipping'], 0)
        self.assertEqual(at_threshold['total'], 930000 - 70000 + 0)

    def test_zero_subtotal(self):
        result = solve({'id': 'G', 'subtotal': 0, 'shipping': 30000})
        self.assertEqual(result, {
            'id': 'G', 'automatic_discount': 0, 'voucher_discount': 0,
            'shipping': 30000, 'total': 30000,
        })

    def test_invalid_boolean(self):
        result = solve({'id': 'H', 'subtotal': True, 'shipping': 30000})
        self.assertEqual(result, {'id': 'H', 'error': 'INVALID_INPUT'})

    def test_invalid_string(self):
        result = solve({'id': 'I', 'subtotal': '100000', 'shipping': 30000})
        self.assertEqual(result, {'id': 'I', 'error': 'INVALID_INPUT'})

    def test_invalid_null(self):
        result = solve({'id': 'J', 'subtotal': None, 'shipping': 30000})
        self.assertEqual(result, {'id': 'J', 'error': 'INVALID_INPUT'})

    def test_invalid_float(self):
        result = solve({'id': 'K', 'subtotal': 100000.5, 'shipping': 30000})
        self.assertEqual(result, {'id': 'K', 'error': 'INVALID_INPUT'})

    def test_invalid_negative(self):
        result = solve({'id': 'L', 'subtotal': -1, 'shipping': 30000})
        self.assertEqual(result, {'id': 'L', 'error': 'INVALID_INPUT'})

    def test_invalid_too_large(self):
        result = solve({'id': 'M', 'subtotal': 1_000_000_001, 'shipping': 30000})
        self.assertEqual(result, {'id': 'M', 'error': 'INVALID_INPUT'})

    def test_invalid_shipping_boolean(self):
        result = solve({'id': 'N', 'subtotal': 100000, 'shipping': True})
        self.assertEqual(result, {'id': 'N', 'error': 'INVALID_INPUT'})

    def test_sample_v1_rows(self):
        self.assertEqual(
            solve({'subtotal': 0, 'shipping': 30000, 'id': 'S1'}),
            {'id': 'S1', 'automatic_discount': 0, 'voucher_discount': 0, 'shipping': 30000, 'total': 30000},
        )
        self.assertEqual(
            solve({'subtotal': 1, 'shipping': 30000, 'id': 'S2'}),
            {'id': 'S2', 'automatic_discount': 0, 'voucher_discount': 0, 'shipping': 30000, 'total': 30001},
        )
        self.assertEqual(
            solve({'subtotal': 419999, 'shipping': 30000, 'id': 'S3'}),
            {'id': 'S3', 'automatic_discount': 0, 'voucher_discount': 0, 'shipping': 30000, 'total': 449999},
        )


if __name__ == '__main__':
    unittest.main()
