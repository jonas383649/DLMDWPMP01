import unittest

from src.common.notifications import *


class TestNotifications(unittest.TestCase):
    def test_notification_constants(self):
        self.assertEqual(len(messages), 8)
        self.assertEqual(len(questions), 9)
        self.assertEqual(len(errors), 3)
        self.assertEqual(len(info), 4)

    def test_programmatic_messages(self):
        value = 'test'
        self.assertTrue(value in choose_option_message(value))
        self.assertTrue(value in confirm_message(value))
        self.assertTrue(value in load_data_question(value))
        self.assertTrue(value in choose_option_error(value))
        self.assertTrue(value in confirm_error(value))


if __name__ == '__main__':
    unittest.main()
