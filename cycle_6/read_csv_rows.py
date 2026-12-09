"""Read each row of a CSV file and print it as a list of strings."""

import csv


def print_rows(filename):
    with open(filename, "r", newline="", encoding="utf-8") as file:
        for row in csv.reader(file):
            print(row)


if __name__ == "__main__":
    path = input("Enter the CSV file name: ")
    try:
        print_rows(path)
    except FileNotFoundError:
        print(f"File not found: {path}")
