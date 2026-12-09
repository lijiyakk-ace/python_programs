"""Copy the 1st, 3rd, 5th, ... lines of one file into another."""


def copy_odd_lines(source_name, destination_name):
    with open(source_name, "r", encoding="utf-8") as source:
        with open(destination_name, "w", encoding="utf-8") as destination:
            for line_number, line in enumerate(source, start=1):
                if line_number % 2 == 1:
                    destination.write(line)


if __name__ == "__main__":
    source = input("Enter the source file name: ")
    destination = input("Enter the destination file name: ")
    try:
        copy_odd_lines(source, destination)
        print(f"Odd-numbered lines copied to {destination}")
    except FileNotFoundError:
        print(f"Source file not found: {source}")
