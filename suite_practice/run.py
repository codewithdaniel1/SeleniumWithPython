import argparse
import json
from pathlib import Path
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


def return_total(paid_cents, returned_cents):
    if not 0 <= returned_cents <= paid_cents:
        raise ValueError("The return must fit inside the payment")
    return paid_cents - returned_cents


class ReturnTests(unittest.TestCase):
    def test_sample_returns(self):
        path = Path(__file__).with_name("returns.json")
        for row in json.loads(path.read_text(encoding="utf-8")):
            with self.subTest(row=row["label"]):
                self.assertEqual(return_total(row["paid"], row["returned"]), row["balance"])

    def test_reject_return_above_payment(self):
        with self.assertRaises(ValueError):
            return_total(975, 1000)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--suite", choices=("cart", "returns", "all"), default="all")
    parser.add_argument("--summary", action="store_true")
    parser.add_argument("--failfast", action="store_true", help="stop at the first failing test")
    args = parser.parse_args()
    groups = {"cart": CartTests, "returns": ReturnTests}
    classes = groups.values() if args.suite == "all" else [groups[args.suite]]
    tests = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(group) for group in classes)
    result = unittest.TextTestRunner(verbosity=2, failfast=args.failfast).run(tests)
    if args.summary:
        summary = {"suite": args.suite, "tests": result.testsRun,
                   "failures": len(result.failures), "errors": len(result.errors)}
        print(json.dumps(summary))
    raise SystemExit(0 if result.wasSuccessful() else 1)
