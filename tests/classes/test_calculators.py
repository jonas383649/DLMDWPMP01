import unittest
from pandas import Series, DataFrame

from src.classes.calculators import Calculator, TrainDataCalculator, TestDataCalculator


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_residual_square(self):
        a = 4
        b = 2
        self.assertEqual(self.calculator.residual_square(a, b), 4)

    def test_residual_square_sum(self):
        a = Series([4, 3, 2])
        b = Series([2, 2, 2])
        self.assertEqual(self.calculator.residual_square_sum(a, b), 5)


class TestTrainDataCalculator(unittest.TestCase):
    def setUp(self):
        self.train_data_calculator = TrainDataCalculator()

    def test_get_closest_function(self):
        initial_column = Series([1, 2, 3, 4, 5])

        comparative_columns = DataFrame({
            'y1': [1, 2, 3, 4, 5],
            'y2': [2, 3, 4, 5, 6],
            'y3': [5, 4, 3, 2, 1]
        })

        expected_result = Series([1, 2, 3, 4, 5])

        self.assertTrue(self.train_data_calculator.get_closest_function(initial_column, comparative_columns).equals(
            expected_result
        ))


class TestTestDataCalculator(unittest.TestCase):
    def setUp(self):
        self.test_data_calculator = TestDataCalculator()

    def test_get_closest_function(self):
        index = 2
        value = 3
        ideal_functions = [Series([1, 2, 3, 4, 5]), Series([2, 3, 4, 5, 6]), Series([5, 4, 3, 2, 1])]

        expected_result = Series([1, 2, 3, 4, 5])

        self.assertTrue(self.test_data_calculator.get_closest_function(index, value, ideal_functions).equals(
            expected_result
        ))


if __name__ == '__main__':
    unittest.main()
