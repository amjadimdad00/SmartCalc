import unittest
import math

from calc import calculate


class TestCalculator(unittest.TestCase):

    # Basic Arithmetic Tests

    def test_addition(self):
        self.assertEqual(calculate(10, "+", 5), 15)

    def test_subtraction(self):
        self.assertEqual(calculate(10, "-", 5), 5)

    def test_multiplication(self):
        self.assertEqual(calculate(10, "*", 5), 50)

    def test_division(self):
        self.assertEqual(calculate(10, "/", 5), 2)

    def test_division_by_zero(self):
        self.assertEqual(
            calculate(10, "/", 0),
            "Error: Cannot divide by zero!"
        )

    def test_floor_division(self):
        self.assertEqual(calculate(10, "//", 3), 3)

    def test_modulus(self):
        self.assertEqual(calculate(10, "%", 3), 1)

    def test_modulus_by_zero(self):
        self.assertEqual(
            calculate(10, "%", 0),
            "Error: Cannot divide by zero!"
        )

    def test_power(self):
        self.assertEqual(calculate(2, "**", 3), 8)

    # Powers and Roots Tests

    def test_square(self):
        self.assertEqual(calculate(5, "square"), 25)

    def test_cube(self):
        self.assertEqual(calculate(3, "cube"), 27)

    def test_square_root(self):
        self.assertEqual(calculate(25, "sqrt"), 5)

    def test_negative_square_root(self):
        self.assertEqual(
            calculate(-25, "sqrt"),
            "Error: Negative square root!"
        )

    def test_cube_root(self):
        self.assertEqual(calculate(27, "cbrt"), 3)

    # Trigonometry Tests

    def test_sin(self):
        self.assertAlmostEqual(calculate(30, "sin"), 0.5)

    def test_cos(self):
        self.assertAlmostEqual(calculate(60, "cos"), 0.5)

    def test_tan(self):
        self.assertAlmostEqual(calculate(45, "tan"), 1)

    def test_tan_undefined(self):
        self.assertEqual(
            calculate(90, "tan"),
            "Error: Tangent is undefined!"
        )

    # Inverse Trigonometry Tests

    def test_asin(self):
        self.assertAlmostEqual(calculate(0.5, "asin"), 30)

    def test_acos(self):
        self.assertAlmostEqual(calculate(0.5, "acos"), 60)

    def test_atan(self):
        self.assertAlmostEqual(calculate(1, "atan"), 45)

    # Logarithm Tests

    def test_ln(self):
        self.assertAlmostEqual(calculate(math.e, "ln"), 1)

    def test_log(self):
        self.assertEqual(calculate(100, "log"), 2)

    def test_log2(self):
        self.assertEqual(calculate(8, "log2"), 3)

    # Other Mathematical Tests

    def test_absolute(self):
        self.assertEqual(calculate(-10, "abs"), 10)

    def test_factorial(self):
        self.assertEqual(calculate(5, "fact"), 120)

    def test_factorial_negative(self):
        self.assertEqual(
            calculate(-5, "fact"),
            "Error: Factorial requires a non-negative integer!"
        )

    def test_ceiling(self):
        self.assertEqual(calculate(4.2, "ceil"), 5)

    def test_floor(self):
        self.assertEqual(calculate(4.8, "floor"), 4)

    # Constants Tests

    def test_pi(self):
        self.assertEqual(calculate(0, "pi"), math.pi)

    def test_e(self):
        self.assertEqual(calculate(0, "e"), math.e)

    # Invalid Operator Test

    def test_invalid_operator(self):
        self.assertEqual(
            calculate(10, "invalid", 5),
            "Invalid operator!"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
