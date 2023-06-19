from functions import *

if __name__ == '__main__':
    introduction()

    persistence = Persistence()
    persistence.connect()

    test_data = get_data(Data.TEST)
    train_data = get_data(Data.TRAIN)
    ideal_data = get_data(Data.IDEAL)

    ideal_functions = get_ideal_functions(train_data, ideal_data)
    assign_ideal_functions(test_data, ideal_functions)

    show_ideal_functions(train_data, ideal_functions)
    show_function_assignments(test_data, ideal_functions)

    print_calculated_data(test_data, train_data, ideal_data)
