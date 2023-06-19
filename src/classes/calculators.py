from typing import Union

from pandas import Series, DataFrame


class Calculator:
    """A calculator class that provides basic math functions for residual square calculation."""

    def residual_square_sum(self, a: Series, b: Series) -> int:
        """
        Computes the sum of the residual square of two given Pandas Series with the same length.

        Parameters:
            a (Series): The first Pandas Series.
            b (Series): The second Pandas Series.

        Returns:
            int: The sum of the residual square of the two given Series.
        """
        return (self.residual_square(a, b)).sum()

    @staticmethod
    def residual_square(a: Union[int, Series], b: Union[int, Series]) -> Union[int, Series]:
        """
        Computes the residual square of two given values or Pandas Series.

        Parameters:
            a (Union[int, Series]): The first value or Series.
            b (Union[int, Series]): The second value or Series.

        Returns:
            Union[int, Series]: The residual square of the two given values or Series.
        """
        return (a - b) ** 2


class TrainDataCalculator(Calculator):
    """A calculator class that provides functions for train data calculations."""

    def get_closest_function(self, initial_column: Series, comparative_columns: DataFrame) -> Series:
        """
        Computes the function from a given DataFrame that is closest to the initial column.

        Parameters:
            initial_column (Series): The initial column to compare to.
            comparative_columns (DataFrame): The DataFrame containing columns to compare to.

        Returns:
            Series: The closest column in the given DataFrame to the initial column.
        """
        residual_square_sums = {}

        for column in comparative_columns:
            residual_square_sums[column] = self.residual_square_sum(initial_column, comparative_columns[column])

        nearest_column = min(residual_square_sums, key=residual_square_sums.get)

        return comparative_columns[nearest_column]


class TestDataCalculator(Calculator):
    """A calculator class that provides functions for test data calculations."""

    def get_closest_function(self, index: int, value: int, ideal_functions: [Series]) -> Series:
        """
        Computes the closest ideal function for a given test data value.

        Parameters:
            index (int): The index of the test data value.
            value (int): The value of the test data.
            ideal_functions ([Series]): A list of ideal functions to compare to.

        Returns:
            Series: The closest ideal function to the given test data value.
        """
        return min(ideal_functions, key=lambda column: self.residual_square(value, column.get(index)))
