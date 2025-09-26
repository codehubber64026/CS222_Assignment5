import unittest
from assignment5 import fahrenheit_to_celsius, fibonacci

class TestAssignment5(unittest.TestCase):

    # Unit tests for fahrenheit_to_celsius
    def test_fahrenheit_to_celsius_positive(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(32), 0.0)
        self.assertAlmostEqual(fahrenheit_to_celsius(212), 100.0)
        self.assertAlmostEqual(fahrenheit_to_celsius(68), 20.0)

    def test_fahrenheit_to_celsius_negative(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(-4), -20.0)

    def test_fahrenheit_to_celsius_exceptions(self):
        with self.assertRaises(TypeError):
            fahrenheit_to_celsius("abc")
        with self.assertRaises(TypeError):
            fahrenheit_to_celsius(None)

    # Unit tests for fibonacci
    def test_fibonacci_base_cases(self):
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)

    def test_fibonacci_positive_integers(self):
        self.assertEqual(fibonacci(2), 1)
        self.assertEqual(fibonacci(3), 2)
        self.assertEqual(fibonacci(7), 13)
        self.assertEqual(fibonacci(10), 55)

    def test_fibonacci_exceptions(self):
        with self.assertRaises(TypeError):
            fibonacci(1.5)
        with self.assertRaises(TypeError):
            fibonacci("a")
        with self.assertRaises(ValueError):
            fibonacci(-5)

unittest.main()