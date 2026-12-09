"""Write a dictionary to a CSV file, then read and display the CSV contents."""

import csv


def write_and_display(dictionary, filename):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(dictionary.keys())
        writer.writerow(dictionary.values())

    with open(filename, "r", newline="", encoding="utf-8") as file:
        for row in csv.reader(file):
            print(row)


if __name__ == "__main__":
    book = {"title": "Learning Python", "author": "A. Writer", "price": 599}
    output_file = "dictionary.csv"
    write_and_display(book, output_file)
    print(f"CSV written to {output_file}")
