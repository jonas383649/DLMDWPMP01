import getpass

import pandas as pd
import sqlalchemy as db
import sqlalchemy_utils as db_utils
from pandas import DataFrame
from sqlalchemy.exc import OperationalError

from src.common.interaction import *
from src.data.data import Data


class Persistence:
    """A singleton class for connecting to a MySQL database and performing data persistence operations."""

    __instance = None

    _engine = None
    _connection = None
    _meta_data = None

    def __new__(cls):
        # Create a new instance of the class if it does not already exist.
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)

        return cls.__instance

    def save_data(self, df: DataFrame, data: Data):
        """
        Save the given DataFrame to the database with the specified Data enum.

        Parameters:
            df: The test data to assign the ideal functions to.
            data: A list of ideal functions to assign to the test data.
        """
        if self._connection is None:
            print(errors['save_data'])
            self.connect()

        if self._connection:
            df.to_sql(con=self._connection, name=self._get_table_name(data), if_exists='replace')
            self._meta_data.reflect(bind=self._engine)
            print(messages['saved'])

    def load_data(self, data: Data) -> DataFrame:
        """
        Load the data from the database with the specified Data enum.

        Parameters:
            data: The Data enum specifying the type of data to load.

        Returns:
            The DataFrame containing the loaded data from the database.
        """
        if self._connection is None:
            print(errors['load_data'])
            self.connect()

        if self._connection:
            self._meta_data.reflect(bind=self._engine)
            select_data = db.select(self._meta_data.tables[self._get_table_name(data)])

            return pd.read_sql(sql=select_data, con=self._connection, index_col='x')

    def check_data(self, data: Data) -> bool:
        """
        Check whether data exists in the database with the specified Data enum.

        Parameters:
            data: The Data enum specifying the type of data to check.

        Returns:
            True if data exists in the database with the specified Data enum, False otherwise.
        """
        if self._connection:
            inspector = db.inspect(self._engine)

            if inspector.has_table(self._get_table_name(data)) and not self.load_data(data).empty:
                return True

        return False

    def connect(self):
        """Connect to the database using the user's credentials and prompt for input if necessary."""
        if confirm(questions['connect']):
            while True:
                username = input(messages['username'])
                password = getpass.getpass(messages['password'])
                database = input(messages['database'])

                db_url = f'mysql+pymysql://{username}:{password}@localhost/{database}'

                try:
                    self._engine = db.create_engine(db_url)

                    if not db_utils.database_exists(self._engine.url):
                        db_utils.create_database(self._engine.url)

                    self._connection = self._engine.connect()
                    self._meta_data = db.MetaData()

                    print(messages['database_connected'])
                    break

                except OperationalError:
                    print(errors['connect'])
                    if not confirm(questions['connect_again']):
                        break

    @staticmethod
    def _get_table_name(data: Data):
        return f'{data.name.lower()}_data'
