import unittest
from shopping import apply_discount

class TestShopping(unittest.TestCase):
    def test_apply_discount(self):
        self.assertEqual(apply_discount(100, 10), 90.0)
        self.assertEqual(apply_discount(200, 50), 100.0)
        self.assertEqual(apply_discount(-10, 10), "Error: Price cannot be negative")
        self.assertEqual(apply_discount(100, 110), "Error: Invalid discount")

if __name__ == "__main__":
    unittest.main()
