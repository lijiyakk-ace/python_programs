"""Demonstrate multilevel inheritance for a Python book."""


class Publisher:
    def __init__(self, publisher_id, publisher_name):
        self.publisher_id = publisher_id
        self.publisher_name = publisher_name

    def display(self):
        print(f"Publisher ID: {self.publisher_id}")
        print(f"Publisher name: {self.publisher_name}")


class Book(Publisher):
    def __init__(self, publisher_id, publisher_name, title, author):
        super().__init__(publisher_id, publisher_name)
        self.title = title
        self.author = author

    def display(self):
        super().display()
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")


class Python(Book):
    def __init__(self, publisher_id, publisher_name, title, author, price, no_of_pages):
        super().__init__(publisher_id, publisher_name, title, author)
        self.price = price
        self.no_of_pages = no_of_pages

    def display(self):
        super().display()
        print(f"Price: {self.price:.2f}")
        print(f"Number of pages: {self.no_of_pages}")


if __name__ == "__main__":
    book = Python("P101", "Tech Books", "Learning Python", "A. Writer", 599.00, 420)
    book.display()
