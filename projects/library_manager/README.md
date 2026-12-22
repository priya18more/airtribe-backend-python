1. Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?

`LibraryItem` is abstract because it defines template for all library items but leaves some behavior (like late fees) to each concrete type. The `@abstractmethod` on `late_fee` forces every subclass to provide its own implementation. If `DVD` does not implement `late_fee()`, Python raises a `TypeError` when you try to create a `DVD()` instance, so incomplete subclasses cannot be used by accident.

2. What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?

`__available` is name-mangled by Python to something like `_LibraryItem__available`, so reading `item.__available` from outside does not access the real attribute and typically raises `AttributeError`. We use `is_available()` as a public getter so callers can check availability safely without depending on private internals. That keeps encapsulation: the class controls how the flag is read and updated (`mark_borrowed` / `mark_returned`).

3. What is the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a "class attribute" shared by every item; it is updated once per new object and counts how many items exist in total. `self.title` is an "instance attribute" that belongs to one specific object, so each book, magazine, or DVD has its own title. Changing one item’s `title` does not affect others, while `total_items` is the same value no matter which item you ask through.
