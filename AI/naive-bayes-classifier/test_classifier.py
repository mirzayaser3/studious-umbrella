import unittest
from classifier import NaiveBayes, tokenize


class ClassifierTests(unittest.TestCase):
    def test_tokenize(self):
        self.assertEqual(tokenize("Hello, WORLD!"), ["hello", "world"])

    def test_prediction(self):
        model = NaiveBayes().fit([("yes", "excellent"), ("no", "terrible")])
        self.assertEqual(model.predict("excellent"), "yes")
        self.assertEqual(model.predict("terrible"), "no")

    def test_empty_training(self):
        with self.assertRaises(ValueError):
            NaiveBayes().fit([])


if __name__ == "__main__":
    unittest.main()
