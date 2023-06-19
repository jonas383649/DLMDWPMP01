import unittest
from unittest.mock import patch

from src.common.interaction import *


class TestInteraction(unittest.TestCase):
    def test_confirm_with_valid_input(self):
        with patch('builtins.input', return_value='y'):
            self.assertTrue(confirm('Do you confirm?'))

        with patch('builtins.input', return_value='n'):
            self.assertFalse(confirm('Do you confirm?'))

        with patch('builtins.input', return_value='yes'):
            self.assertTrue(confirm('Do you confirm?'))

        with patch('builtins.input', return_value='no'):
            self.assertFalse(confirm('Do you confirm?'))

    @patch('builtins.print')
    def test_confirm_with_invalid_input(self, mock_print):
        with patch('builtins.input', side_effect=['invalid', 'n']):
            confirm('Do you confirm?')
            mock_print.assert_called_with(confirm_error('invalid'))

    def test_choose_option_with_valid_input(self):
        options = ['Option A', 'Option B', 'Option C']

        with patch('builtins.input', return_value='1'):
            self.assertEqual(choose_option(options), 'Option A')

        with patch('builtins.input', return_value='2'):
            self.assertEqual(choose_option(options), 'Option B')

        with patch('builtins.input', return_value='3'):
            self.assertEqual(choose_option(options), 'Option C')

        with patch('builtins.input', return_value='Option A'):
            self.assertEqual(choose_option(options), 'Option A')

        with patch('builtins.input', return_value='Option B'):
            self.assertEqual(choose_option(options), 'Option B')

        with patch('builtins.input', return_value='Option C'):
            self.assertEqual(choose_option(options), 'Option C')

    @patch('builtins.print')
    def test_choose_option_with_invalid_input(self, mock_print):
        options = ['Option A', 'Option B', 'Option C']

        with patch('builtins.input', side_effect=['4', '1']):
            choose_option(options)
            mock_print.assert_called_with(choose_option_error('4'))

        with patch('builtins.input', side_effect=['invalid', 'Option A']):
            choose_option(options)
            mock_print.assert_called_with(choose_option_error('invalid'))


if __name__ == '__main__':
    unittest.main()
