from src.common.notifications import *


def confirm(message: str) -> bool:
    """
    Asks the user for confirmation with the given message and returns a boolean value indicating whether the user
    confirmed or not.

    Parameters:
        message: A string representing the message to display to the user.

    Returns:
        A boolean value indicating whether the user confirmed (True) or not (False).

    Raises:
        InvalidChoice: If the user's input is not a valid choice (i.e., not 'y', 'n', 'yes', or 'no').
    """
    while True:
        try:
            choice = _get_choice(input(confirm_message(message)), ['y', 'n', 'yes', 'no'])

            if choice in ['y', 'yes']:
                return True
            else:
                return False

        except InvalidChoice as error:
            print(confirm_error(error.choice))


def choose_option(options: [str]):
    """
    Displays a list of options to the user and asks them to choose one. Returns the chosen option.

    Parameters:
        options: A list of strings representing the options to display to the user.

    Returns:
        The chosen option as a string.

    Raises:
        InvalidChoice: If the user's input is not a valid choice (i.e., not one of the options or a number
            corresponding to an option).
    """
    while True:
        message = ''

        for index, option in enumerate(options):
            message += f'{index + 1}: {option}\n'

        message = choose_option_message(message)

        try:
            return _get_choice(input(message), options, numbers_allowed=True)

        except InvalidChoice as error:
            print(choose_option_error(error.choice))


def _get_choice(user_input: str, options: [str], numbers_allowed: bool = True):
    options_lower = [option.lower() for option in options]

    if user_input.lower() in options_lower:
        return options[options_lower.index(user_input.lower())]
    elif numbers_allowed and user_input in map(str, range(1, len(options) + 1)):
        return options[int(user_input) - 1]
    else:
        raise InvalidChoice(user_input)


class InvalidChoice(Exception):
    """Custom exception to raise when the user enters an invalid input."""
    def __init__(self, choice: str):
        self.choice = choice
