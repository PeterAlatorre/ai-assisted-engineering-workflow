import unittest

from shipping import shipping_cost_cents


class ShippingCostTests(unittest.TestCase):
    def test_subtotal_below_threshold_has_standard_shipping(self):
        self.assertEqual(shipping_cost_cents(4999), 499)

    def test_subtotal_at_threshold_has_free_shipping(self):
        self.assertEqual(shipping_cost_cents(5000), 0)

    def test_subtotal_above_threshold_has_free_shipping(self):
        self.assertEqual(shipping_cost_cents(5001), 0)


if __name__ == "__main__":
    unittest.main()
