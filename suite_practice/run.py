import unittest


def total_cents(price_cents, quantity):
    return price_cents * quantity


class CartTests(unittest.TestCase):
    def test_one_item(self):
        self.assertEqual(total_cents(325, 1), 325)
    def test_more_than_one(self):
        self.assertEqual(total_cents(325, 3), 975)

    def test_empty_cart(self):
        self.assertEqual(total_cents(325, 0), 0)

if __name__ == "__main__":
    unittest.main()
