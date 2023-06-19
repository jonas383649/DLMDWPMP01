import unittest
from unittest.mock import patch

from src.functions import *


class TestFunctions(unittest.TestCase):
    def setUp(self):
        self.test_data = DataFrame({'x': [1, 2, 3], 'y': [4, 5, 6]})

        self.ideal_functions = [
            Series([4, 3, 2], name='y1'),
            Series([5, 5, 5], name='y2')
        ]

    @patch('builtins.print')
    @patch('builtins.input')
    def test_introduction_with_confirmation(self, mock_input, mock_print):
        mock_input.side_effect = ['y']
        introduction()
        mock_print.assert_called_with(messages['app_info'])

    @patch('builtins.print')
    @patch('builtins.input')
    def test_introduction_without_confirmation(self, mock_input, mock_print):
        mock_input.side_effect = ['n']
        introduction()
        mock_print.assert_called_with(messages['welcome'])

    @patch('builtins.input')
    @patch.object(Persistence, 'load_data')
    @patch.object(Persistence, 'check_data')
    def test_get_data_with_load_confirmation(self, mock_check_data, mock_load_data, mock_input):
        mock_check_data.return_value = True
        mock_input.side_effect = ['y']

        get_data(Data.TEST)

        mock_check_data.assert_called_with(Data.TEST)
        mock_load_data.assert_called_with(Data.TEST)

    @patch('builtins.input')
    @patch('src.functions.import_csv_data')
    @patch.object(Persistence, 'save_data')
    @patch.object(Persistence, 'check_data')
    def test_get_data_with_save_confirmation(self, mock_check_data, mock_save_data, mock_import_csv_data, mock_input):
        mock_check_data.return_value = False
        mock_import_csv_data.return_value = self.test_data
        mock_input.side_effect = ['y']

        get_data(Data.TEST)

        mock_save_data.assert_called_with(self.test_data, Data.TEST)

    @patch('pandas.read_csv')
    def test_import_csv_data(self, mock_read_csv):
        mock_read_csv.return_value = self.test_data

        data = import_csv_data(Data.TEST)
        expected = DataFrame({'y': [4, 5, 6]}, index=[1, 2, 3])

        mock_read_csv.assert_called_with('data/test.csv')
        self.assertTrue(data.equals(expected))

    def test_get_ideal_functions(self):
        test_train_data = DataFrame({
            'y1': [1, 2, 3, 4, 5],
            'y2': [3, 2, 3, 5, 5],
            'y3': [4, 4, 3, 1, 2]
        })

        test_ideal_data = DataFrame({
            'y1': [1, 2, 3, 4, 5],
            'y2': [5, 4, 3, 2, 1],
            'y3': [2, 3, 4, 5, 6]
        })

        expected = [
            Series([1, 2, 3, 4, 5]),
            Series([2, 3, 4, 5, 6]),
            Series([5, 4, 3, 2, 1])
        ]

        ideal_functions = get_ideal_functions(test_train_data, test_ideal_data)

        for i in range(len(expected)):
            self.assertTrue(ideal_functions[i].equals(expected[i]))

    @patch('builtins.input')
    @patch.object(Persistence, 'save_data')
    def test_assign_ideal_functions(self, mock_save_data, mock_input):
        mock_input.side_effect = ['y']

        expected = DataFrame({'x': [1, 2, 3], 'y': [4, 5, 6], 'closest': ['y1', 'y2', 'y2'], 'delta': [0, 0, 1]})

        assign_ideal_functions(self.test_data, self.ideal_functions)

        self.assertTrue(self.test_data.equals(expected))

    @patch('builtins.input')
    def test_assign_ideal_functions_with_closest_assignment(self, mock_input):
        mock_input.side_effect = ['y']

        test_data_with_closest_assignment = DataFrame({'y1': [4, 5, 6], 'closest': ['y1', 'y2', 'y3']})

        assign_ideal_functions(test_data_with_closest_assignment, self.ideal_functions)

        mock_input.assert_called_with(confirm_message(questions['stop_assign']))

    @patch('builtins.input')
    @patch.object(Persistence, 'save_data')
    def test_assign_ideal_functions_with_save_confirmation(self, mock_save_data, mock_input):
        mock_input.side_effect = ['y']

        assign_ideal_functions(self.test_data, self.ideal_functions)

        mock_save_data.assert_called_with(self.test_data, Data.TEST)

    @patch('builtins.input')
    @patch.object(Visualizer, 'show')
    @patch.object(Visualizer, 'remove_plots')
    def test_show_ideal_functions_with_confirmation(self, mock_remove_plots, mock_show, mock_input):
        mock_input.side_effect = ['y']

        train_data = DataFrame({
            'y1': [1, 2, 3],
            'y2': [3, 2, 3]
        })

        show_ideal_functions(train_data, self.ideal_functions)

        mock_show.assert_called_with(info['ideal_functions_title'], info['ideal_functions_description'])
        mock_remove_plots.assert_called()


    @patch('builtins.input')
    @patch.object(Visualizer, 'show')
    @patch.object(Visualizer, 'remove_plots')
    def test_show_ideal_functions_without_confirmation(self, mock_remove_plots, mock_show, mock_input):
        mock_input.side_effect = ['n']

        train_data = DataFrame({
            'y1': [1, 2, 3],
            'y2': [3, 2, 3]
        })

        show_ideal_functions(train_data, self.ideal_functions)

        mock_show.assert_not_called()
        mock_remove_plots.assert_not_called()

    @patch('builtins.input')
    @patch.object(Visualizer, 'show')
    @patch.object(Visualizer, 'remove_plots')
    def test_show_function_assignments_with_confirmation(self, mock_remove_plots, mock_show, mock_input):
        mock_input.side_effect = ['y']

        test_data = DataFrame({'x': [1, 2, 3], 'y': [4, 5, 6], 'closest': ['y1', 'y2', 'y2'], 'delta': [0, 0, 1]})

        show_function_assignments(test_data, self.ideal_functions)

        mock_show.assert_called_with(info['assignments_title'], info['assignments_description'])
        mock_remove_plots.assert_called()

    @patch('builtins.input')
    @patch.object(Visualizer, 'show')
    @patch.object(Visualizer, 'remove_plots')
    def test_show_function_assignments_without_confirmation(self, mock_remove_plots, mock_show, mock_input):
        mock_input.side_effect = ['n']

        test_data = DataFrame({'x': [1, 2, 3], 'y': [4, 5, 6], 'closest': ['y1', 'y2', 'y2'], 'delta': [0, 0, 1]})

        show_ideal_functions(test_data, self.ideal_functions)

        mock_show.assert_not_called()
        mock_remove_plots.assert_not_called()

    @patch('builtins.input')
    @patch('builtins.print')
    def test_print_calculated_data_with_confirmation(self, mock_print, mock_input):
        mock_input.side_effect = ['y', 'test', 'n']

        print_calculated_data(self.test_data)

        mock_print.assert_called_with(self.test_data)

    @patch('builtins.input')
    @patch('builtins.print')
    def test_print_calculated_data_without_confirmation(self, mock_print, mock_input):
        mock_input.side_effect = ['n']

        print_calculated_data(self.test_data)

        mock_print.assert_not_called()


if __name__ == '__main__':
    unittest.main()
