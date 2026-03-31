import unittest
from calculator import add, subtract, multiply, divide


class TestCalculator(unittest.TestCase):

    # Тесты для add 
    def test_add_positive_integers(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(10, 15), 25)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-2, -3), -5)
        self.assertEqual(add(-5, 3), -2)
        self.assertEqual(add(5, -3), 2)

    def test_add_floats(self):
        self.assertAlmostEqual(add(2.5, 3.1), 5.6)
        self.assertAlmostEqual(add(0.1, 0.2), 0.3) 

    def test_add_zero(self):
        self.assertEqual(add(0, 5), 5)
        self.assertEqual(add(7, 0), 7)
        self.assertEqual(add(0, 0), 0)

    # Тесты для subtract 
    def test_subtract_positive_result(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(10, 4), 6)

    def test_subtract_negative_result(self):
        self.assertEqual(subtract(0, 5), -5)
        self.assertEqual(subtract(3, 10), -7)

    def test_subtract_negative_numbers(self):
        self.assertEqual(subtract(-5, -3), -2)
        self.assertEqual(subtract(-5, 3), -8)

    def test_subtract_floats(self):
        self.assertAlmostEqual(subtract(5.5, 2.3), 3.2)

    # Тесты для multiply 
    def test_multiply_positive_integers(self):
        self.assertEqual(multiply(2, 3), 6)
        self.assertEqual(multiply(4, 5), 20)

    def test_multiply_by_zero(self):
        self.assertEqual(multiply(5, 0), 0)
        self.assertEqual(multiply(0, 5), 0)
        self.assertEqual(multiply(0, 0), 0)

    def test_multiply_negative_numbers(self):
        self.assertEqual(multiply(-2, 3), -6)
        self.assertEqual(multiply(2, -3), -6)
        self.assertEqual(multiply(-2, -3), 6)

    def test_multiply_floats(self):
        self.assertAlmostEqual(multiply(2.5, 1.5), 3.75)

    def test_multiply_one(self):
        self.assertEqual(multiply(42, 1), 42)
        self.assertEqual(multiply(1, 42), 42)

    # Тесты для divide 
    def test_divide_normal(self):
        self.assertEqual(divide(10, 2), 5.0)
        self.assertEqual(divide(9, 3), 3.0)

    def test_divide_remainder(self):
        self.assertAlmostEqual(divide(7, 3), 7/3)  
        self.assertAlmostEqual(divide(10, 3), 10/3)

    def test_divide_by_zero_raises_error(self):
        with self.assertRaises(ValueError):
            divide(10, 0)
        with self.assertRaises(ValueError):
            divide(-5, 0)

    def test_divide_negative_numbers(self):
        self.assertEqual(divide(-10, 2), -5.0)
        self.assertEqual(divide(10, -2), -5.0)
        self.assertEqual(divide(-10, -2), 5.0)

    def test_divide_floats(self):
        self.assertAlmostEqual(divide(5.5, 2.2), 2.5)
        self.assertAlmostEqual(divide(1.2, 0.4), 3.0)

    def test_divide_one(self):
        self.assertEqual(divide(42, 1), 42.0)


if __name__ == '__main__':
    unittest.main()