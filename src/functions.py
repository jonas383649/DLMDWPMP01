import pandas as pd
from pandas import DataFrame, Series

from src.classes.calculators import TestDataCalculator, TrainDataCalculator
from src.classes.persistence import Persistence
from src.classes.visualizer import Visualizer
from src.data.data import Data
from src.common.interaction import *


def introduction():
    """
    This function prints the welcome message from the `messages` dictionary and asks the user if they want to
    know more about the app.
    """
    print(messages['welcome'])

    if confirm(questions['app_info']):
        print(messages['app_info'])


def get_data(data: Data):
    """
    Tries to load data from the database. If not found or user doesn't confirm, imports data from a CSV file using
    `import_csv_data` function. Saves imported data using if user confirms. Returns imported or loaded data.

    Parameters:
        data (Data): An object representing the data to be loaded.

    Returns:
        A pandas DataFrame object with the data.
    """
    persistence = Persistence()

    if persistence.check_data(data):
        if confirm(load_data_question(data.name.lower())):
            return persistence.load_data(data)

    imported_data = import_csv_data(data)

    if confirm(save_data_question(data.name.lower())):
        persistence.save_data(imported_data, data)

    return import_csv_data(data)


def import_csv_data(data: Data):
    """
    Imports data from a CSV file.

    Parameters:
        data (Data): An object representing the data to be imported.

    Returns:
        A pandas DataFrame object with the imported data.
    """
    df = pd.read_csv(data.value)
    df = df.set_index('x')
    df = df.sort_index()

    return df


def get_ideal_functions(train_data: DataFrame, ideal_data: DataFrame):
    """
    Calculates ideal functions for each column of the training data using `TrainDataCalculator`. Returns list of the
    ideal functions.

    Parameters:
        train_data (pandas DataFrame): DataFrame object representing the training data.
        ideal_data (pandas DataFrame): DataFrame object representing the ideal data.

    Returns:
        List of functions, where each function is represented as a tuple containing the function type and the function
        parameters.
    """
    calculator = TrainDataCalculator()

    ideal_functions = [calculator.get_closest_function(train_data[col], ideal_data) for col in train_data]
    print(messages['determined'])

    return ideal_functions


def assign_ideal_functions(test_data: DataFrame, ideal_functions: [Series]):
    """
    Assigns the closest ideal function to each value in test_data to a new column 'closest'
    and calculates the residual square and stores it in a new column 'delta'.

    Only the closest and delta values with `delta <= 2` are saved.

    Parameters:
        test_data (DataFrame): The test data to assign the ideal functions to.
        ideal_functions ([Series]): A list of ideal functions to assign to the test data.
    """
    if 'closest' in test_data.columns and not test_data['closest'].empty:
        if confirm(questions['stop_assign']):
            return

    calculator = TestDataCalculator()
    persistence = Persistence()

    functions = []
    deltas = []

    for index, value in test_data['y'].items():
        closest = calculator.get_closest_function(index, value, ideal_functions)
        delta = calculator.residual_square(value, closest.get(index))

        if delta <= 2:
            functions.append(closest.name)
            deltas.append(delta)
        else:
            functions.append(None)
            deltas.append(None)

    test_data['closest'] = functions
    test_data['delta'] = deltas

    if confirm(questions['save_assignments']):
        persistence.save_data(test_data, Data.TEST)


def show_ideal_functions(train_data: DataFrame, ideal_functions: [Series]):
    """
    Shows the ideal functions calculated for each column of the training data using `Visualizer`.

    Parameters:
        train_data (pandas DataFrame): A DataFrame object representing the training data.
        ideal_functions (list of pandas Series): A list of Series objects representing the ideal functions for each
        column of the training data.
    """
    if confirm(questions['show_ideal_functions']):
        visualizer = Visualizer()

        for train_col, ideal_function in zip(train_data, ideal_functions):
            visualizer.add_plot(f"Function: {ideal_function.name}", [train_data[train_col], ideal_function])

        visualizer.show(info['ideal_functions_title'], info['ideal_functions_description'])
        visualizer.remove_plots()


def show_function_assignments(test_data: DataFrame, ideal_functions: [Series]):
    """
    Shows the function assignments calculated for the test data using `Visualizer`.

    Parameters:
        test_data (pandas DataFrame): A DataFrame object representing the test data.
        ideal_functions (list of pandas Series): A list of Series objects representing the ideal functions for each
        column of the training data.
    """
    if confirm(questions['show_assignments']):
        visualizer = Visualizer()

        for function in ideal_functions:
            fitting_test_data = test_data[(test_data.closest == function.name) & (test_data.delta < 1)]
            visualizer.add_plot(str(function.name), [fitting_test_data.y, function])

        visualizer.show(info['assignments_title'], info['assignments_description'])
        visualizer.remove_plots()


def print_calculated_data(*args: DataFrame):
    """
    Prints the calculated data to the console.

    Parameters:
        *dataframes (pandas DataFrame): Variable number of DataFrame objects representing the calculated data.
    """
    if confirm(questions['print_calculated_data']):
        while True:
            options = [e.name.lower() for e in Data]
            chosen_option = choose_option(options)

            index = options.index(chosen_option)

            # show the complete dataframe
            pd.set_option('display.max_rows', None)
            pd.set_option('display.max_columns', None)
            pd.set_option('display.width', None)
            pd.set_option('display.max_colwidth', None)

            print(args[index])

            if not confirm(questions['print_further_data']):
                break
