from models import Book, Magazine, DVD, Member

def main():
    book = Book("Python 101", 1, "A. Rao")
    magazine = Magazine("National Geographic", 2, "10")
    dvd = DVD("The Matrix", 3, 120)

    alice = Member("Alice", 101)
    bob = Member("Bob", 102, max_items=1)

    try:
        alice.borrow(book)
        print(f"{alice.name} borrowed:", book.describe())
        bob.borrow(book)
        print(f"{bob.name} borrowed:", book.describe())
    except ValueError as e:
        print(f"Sorry {bob.name}, You can not borrow:", e)

    try:
        bob.borrow(magazine)
        print("Bob borrowed:", magazine.describe())
        bob.borrow(dvd)
        print("Bob borrowed:", dvd.describe())
    except ValueError as e:
        print(f"Sorry {bob.name}, {e} is {bob.max_items}")

    try:
        alice.return_item(magazine)
        print("Alice returned:", magazine.describe())
    except ValueError as e:
        print(f"Sorry {alice.name}, {e} - {magazine.title}")

    try:
        items = [book, magazine, dvd]
        for item in items:
            print(item.describe(), "-> late fee for 3 days: Rs.", item.late_fee(3))
    except ValueError as e:
        print(f"Sorry, {e}")

    print("\n Total items created:", Book.total_items)


if __name__ == "__main__":
    main()
