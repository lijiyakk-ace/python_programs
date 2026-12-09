"""Read a text file line by line and store its lines in a list."""


def read_lines(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return [line.rstrip("\n") for line in file]


if __name__ == "__main__":
    path = input("Enter the input file name: ")
    try:
        lines = read_lines(path)
        print(lines)
    except FileNotFoundError:
        print(f"File not found: {path}")
