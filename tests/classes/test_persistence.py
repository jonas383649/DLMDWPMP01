import unittest
from unittest.mock import patch, MagicMock

from pandas import DataFrame
from sqlalchemy.exc import OperationalError

from src.classes.persistence import Persistence
from src.data.data import Data
from src.common.notifications import *


class TestPersistence(unittest.TestCase):
    def setUp(self):
        self.persistence = Persistence()
        self.test_data = DataFrame({'x': [1, 2, 3], 'y': [4, 5, 6]})

        self.persistence._engine = MagicMock()
        self.persistence._connection = MagicMock()
        self.persistence._meta_data = MagicMock()

    @patch.object(Persistence, 'connect')
    def test_save_data_calls_connect_if_no_connection_exists(self, mock_connect):
        self.persistence._connection = None

        self.persistence.save_data(self.test_data, Data.TEST)

        mock_connect.assert_called()

    @patch('pandas.DataFrame.to_sql')
    def test_save_data_successfully_saves_data(self, mock_to_sql):
        self.persistence.save_data(self.test_data, Data.TEST)

        mock_to_sql.assert_called_with(con=self.persistence._connection, name='test_data', if_exists='replace')

    @patch.object(Persistence, 'connect')
    def test_load_data_calls_connect_if_no_connection_exists(self, mock_connect):
        self.persistence._connection = None

        self.persistence.load_data(Data.TEST)

        mock_connect.assert_called()

    @patch('sqlalchemy.select')
    @patch('pandas.read_sql')
    def test_load_data_successfully_saves_dat(self, mock_read_sql, mock_select):
        mock_read_sql.return_value = self.test_data
        mock_select.return_value = None

        loaded_data: DataFrame = self.persistence.load_data(Data.TEST)
        self.assertTrue(loaded_data.equals(self.test_data))

        mock_read_sql.assert_called()

    def test_check_data_returns_false_if_no_connection_exists(self):
        self.persistence._connection = None

        self.assertFalse(self.persistence.check_data(Data.TEST))

    @patch.object(Persistence, 'load_data')
    def test_check_data_returns_false_when_table_is_empty(self, mock_load_data):
        mock_load_data.return_value = DataFrame()

        result = self.persistence.check_data(Data.TEST)
        self.assertFalse(result)

        mock_load_data.assert_called_with(Data.TEST)

    @patch.object(Persistence, 'load_data')
    def test_check_data_returns_true_when_table_has_data(self, mock_load_data):
        mock_load_data.return_value = self.test_data

        result = self.persistence.check_data(Data.TEST)
        self.assertTrue(result)

        mock_load_data.assert_called_with(Data.TEST)

    @patch('builtins.input')
    @patch('getpass.getpass')
    @patch('sqlalchemy.create_engine')
    def test_connect_sets_up_the_database(self, mock_create_engine, mock_getpass, mock_input):
        mock_create_engine.return_value = MagicMock()
        mock_getpass.return_value = 'test_password'
        mock_input.side_effect = ['y', 'test_user', 'test_database']

        self.persistence._engine = None
        self.persistence._connection = None
        self.persistence._meta_data = None

        self.persistence.connect()

        self.assertIsNotNone(self.persistence._engine)
        self.assertIsNotNone(self.persistence._connection)
        self.assertIsNotNone(self.persistence._meta_data)

    @patch('builtins.input')
    @patch('getpass.getpass')
    @patch('sqlalchemy.create_engine')
    @patch('sqlalchemy_utils.database_exists')
    @patch('sqlalchemy_utils.create_database')
    def test_connect_creates_new_database_when_not_exists(
        self,
        mock_create_database,
        mock_database_exists,
        mock_create_engine,
        mock_getpass,
        mock_input
    ):
        mock_database_exists.return_value = False
        mock_create_engine.return_value = MagicMock()
        mock_getpass.return_value = 'test_password'
        mock_input.side_effect = ['y', 'test_user', 'test_database']

        self.persistence._engine = None
        self.persistence._connection = None
        self.persistence._meta_data = None

        self.persistence.connect()

        self.assertIsNotNone(self.persistence._engine)
        self.assertIsNotNone(self.persistence._connection)
        self.assertIsNotNone(self.persistence._meta_data)

        mock_create_database.assert_called()

    @patch('builtins.print')
    @patch('builtins.input')
    @patch('getpass.getpass')
    @patch('sqlalchemy.create_engine')
    def test_connect_raises_error_when_connection_fails(self, mock_create_engine, mock_getpass, mock_input, mock_print):
        mock_create_engine.side_effect = OperationalError("mock_error", {}, None)
        mock_getpass.return_value = 'test_password'
        mock_input.side_effect = ['y', 'test_user', 'test_database', 'n']

        self.persistence.connect()

        mock_print.assert_called_with(errors['connect'])


if __name__ == '__main__':
    unittest.main()
