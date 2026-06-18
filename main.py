import pandas as pd
from prettytable import PrettyTable

df = None


def show_menu():
    menu = PrettyTable()

    menu.field_names = ["OPTION", "ACTION"]

    menu.add_row(["1", "Load Dataset"])
    menu.add_row(["2", "Show Dataset Information"])
    menu.add_row(["3", "Dataset Shape"])
    menu.add_row(["4", "Summary Statistics"])
    menu.add_row(["5", "View First 5 Rows"])
    menu.add_row(["6", "View Last 5 Rows"])
    menu.add_row(["7", "Show Columns Names"])
    menu.add_row(["8", "Missing Values"])
    menu.add_row(["9", "Exit"])

    print(menu)


def dataset_loaded():
    if df is None:
        print()
        print("Please load a dataset first")
        return False
    return True


def dataset_information():
    if dataset_loaded():
        print()
        df.info()


def dataset_shape():
    if dataset_loaded():
        print()
        rows, columns = df.shape
        print(f"Number of Rows: {rows}\n"
              f"Number of Columns: {columns}")


def dataset_statistics():
    if dataset_loaded():
        print()
        print(df.describe())


def dataset_head():
    if dataset_loaded():
        print()
        print(df.head())


def dataset_tail():
    if dataset_loaded():
        print()
        print(df.tail())


def dataset_columns():
    if dataset_loaded():
        print()

        columns_table = PrettyTable()
        columns_table.field_names = ["Columns"]

        for column in df.columns:
            columns_table.add_row([column])

        print(columns_table)


def dataset_missing_values():
    if dataset_loaded():
        print()
        print(df.isnull().sum())


while True:
    show_menu()

    choice = input("Enter choice: ")

    if choice == "1":
        filename = input("Enter Dataset filename: ")

        try:
            df = pd.read_csv(filename)
            print(f"{filename} loaded successfully!")
            print(f"Rows: {df.shape[0]}")
            print(f"Columns: {df.shape[1]}")

        except Exception as e:
            print("Error", e)

    elif choice == "2":
        dataset_information()

    elif choice == "3":
        dataset_shape()

    elif choice == "4":
        dataset_statistics()

    elif choice == "5":
        dataset_head()

    elif choice == "6":
        dataset_tail()

    elif choice == "7":
        dataset_columns()

    elif choice == "8":
        dataset_missing_values()

    elif choice == "9":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
