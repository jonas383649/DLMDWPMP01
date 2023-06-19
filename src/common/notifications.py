import json
import os

# static user notifications
constants_path = os.path.abspath(os.path.join(os.path.dirname(__file__), 'constants.json'))

constants = json.load(open(constants_path, 'r'))

messages = constants['messages']

questions = constants['questions']

errors = constants['errors']

info = constants['info']


# programmatic user notifications
def choose_option_message(options: str):
    return f"Please choose an option:\n{options}Your choice: "


def confirm_message(message: str):
    return f"{message}\nYour choice: "


def load_data_question(data: str):
    return f"It has been found {data} data in the database. Would you like to load the {data} data from the database " \
           f"instead of importing it from the csv file?"


def save_data_question(data: str):
    return f"The {data} data was imported from the csv file. Would you like to save this in the database now?"


def choose_option_error(choice: str):
    return f"Your input '{choice}' is not valid. Please enter either the number or the name of the option you want " \
           f"to choose.\n"


def confirm_error(choice: str):
    return f"Your input '{choice}' is not valid. Please enter either 'y' / 'yes' to confirm or 'n' / 'no' to decline."
