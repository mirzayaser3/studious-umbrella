import unittest
from algorithms import binary_search, fibonacci


class AlgorithmTests(unittest.TestCase):
    def test_binary_search(self):
        self.assertEqual(binary_search([1, 3, 5], 3), 1)
        self.assertEqual(binary_search([], 1), -1)
        self.assertEqual(binary_search([1, 3], 2), -1)

    def test_fibonacci(self):
        self.assertEqual(fibonacci(0), [])
        self.assertEqual(fibonacci(6), [0, 1, 1, 2, 3, 5])
        with self.assertRaises(ValueError):
            fibonacci(-1)


if __name__ == "__main__":
    unittest.main()
