import pandas as pd
from prettytable import PrettyTable


class DatasetExplorer:
    def __init__(self):
        self.df = None

    def show_menu(self):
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

    def dataset_loaded(self):
        if self.df is None:
            print()
            print("Please load a dataset first")
            return False

        return True

    def dataset_information(self):
        if self.dataset_loaded():
            print()
            self.df.info()

    def dataset_shape(self):
        if self.dataset_loaded():
            print()
            rows, columns = self.df.shape
            print(f"Number of Rows: {rows}\n"
                  f"Number of Columns: {columns}")

    def dataset_statistics(self):
        if self.dataset_loaded():
            print()
            print(self.df.describe())

    def dataset_head(self):
        if self.dataset_loaded():
            print()
            print(self.df.head())

    def dataset_tail(self):
        if self.dataset_loaded():
            print()
            print(self.df.tail())

    def dataset_columns(self):
        if self.dataset_loaded():
            print()

            columns_table = PrettyTable()
            columns_table.field_names = ["Columns"]

            for column in self.df.columns:
                columns_table.add_row([column])

            print(columns_table)

    def dataset_missing_values(self):
        if self.dataset_loaded():
            print()
            print(self.df.isnull().sum())


explorer=DatasetExplorer()

while True:

    explorer.show_menu()

    choice = input("Enter choice: ")

    if choice == "1":
        filename = input("Enter Dataset filename: ")

        try:
            explorer.df = pd.read_csv(filename)
            print(f"{filename} loaded successfully!")
            print(f"Rows: {explorer.df.shape[0]}")
            print(f"Columns: {explorer.df.shape[1]}")

        except Exception as e:
            print("Error", e)

    elif choice == "2":
        explorer.dataset_information()

    elif choice == "3":
        explorer.dataset_shape()

    elif choice == "4":
        explorer.dataset_statistics()

    elif choice == "5":
        explorer.dataset_head()

    elif choice == "6":
        explorer.dataset_tail()

    elif choice == "7":
        explorer.dataset_columns()

    elif choice == "8":
        explorer.dataset_missing_values()

    elif choice == "9":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
