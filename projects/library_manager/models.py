from abc import ABC, abstractmethod


class LibraryItem(ABC):
    total_items = 0

    def __init__(self, title, item_id):
        self.title = title
        self.item_id = item_id
        self.__available = True
        LibraryItem.total_items += 1

    def is_available(self):
        return self.__available

    def mark_borrowed(self):
        self.__available = False

    def mark_returned(self):
        self.__available = True

    @abstractmethod
    def late_fee(self, days_late):
        raise NotImplementedError("This method should be implemented by the subclass")

       

class Book(LibraryItem):
    DAILY_RATE = 2.00
    def __init__(self, title, item_id, author):
        super().__init__(title, item_id)
        self.author = author

    def late_fee(self, days_late):
        return self.DAILY_RATE * days_late

    def describe(self):
        return f"Book - {self.title} by {self.author} (ID: {self.item_id})"

class Magazine(LibraryItem):
    DAILY_RATE = 1.00
    
    def __init__(self, title, item_id, issue_number):
        super().__init__(title, item_id)
        self.issue_number = issue_number

    def late_fee(self, days_late):
        return self.DAILY_RATE * days_late

    def describe(self):
        return f"Magazine - {self.title} (Issue: {self.issue_number}) (ID: {self.item_id})"



class DVD(LibraryItem):
    DAILY_RATE = 5.00

    def __init__(self, title, item_id, duration_minutes):
        super().__init__(title, item_id)
        self.duration_minutes = duration_minutes

    def late_fee(self, days_late):
        return self.DAILY_RATE * days_late

    def describe(self):
        return f"DVD - {self.title} ({self.duration_minutes} min) (ID: {self.item_id})"


class Member:
    def __init__(self, name, member_id, max_items=3):
        self.name = name
        self.member_id = member_id
        self.max_items = max_items
        self.__borrowed = []

    def borrow(self, item):
        if len(self.__borrowed) >= self.max_items:
            raise ValueError("You have reached the maximum number of items you can borrow")

        if not item.is_available():
            raise ValueError("Item is not available")

        self.__borrowed.append(item)
        item.mark_borrowed()
        return f"You have borrowed {item.describe()}"

    def return_item(self, item, days_late=0):
        try:
            self.__borrowed.remove(item)
            item.mark_returned()
            return item.late_fee(days_late)
        except ValueError as e:
            raise ValueError(f"Sorry {self.name}, You have not borrowed this item: {item.describe()}")

    def borrowed_titles(self):
        return [item.title for item in self.__borrowed]


            






