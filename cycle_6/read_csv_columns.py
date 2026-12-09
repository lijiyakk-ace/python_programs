"""Print selected columns from a CSV file (column numbers start at 1)."""

import csv


def print_columns(filename, column_numbers):
    indexes = [number - 1 for number in column_numbers]
    with open(filename, "r", newline="", encoding="utf-8") as file:
        for row in csv.reader(file):
            if any(index < 0 or index >= len(row) for index in indexes):
                print(f"Skipping row with too few columns: {row}")
                continue
            print([row[index] for index in indexes])


if __name__ == "__main__":
    path = input("Enter the CSV file name: ")
    try:
        selected = [int(value.strip()) for value in input(
            "Enter column number(s), separated by commas: "
        ).split(",")]
        if any(number < 1 for number in selected):
            raise ValueError("Column numbers must be 1 or greater.")
        print_columns(path, selected)
    except ValueError as error:
        print(f"Invalid column number: {error}")
    except FileNotFoundError:
        print(f"File not found: {path}")
