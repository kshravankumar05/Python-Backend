# main.py
from models import Book, Magazine, DVD, Member

book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Monthly", 2, 45)
dvd = DVD("The Matrix", 3, 136)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

# 1. Borrowing with error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

# 2. Borrow limit: Alice can hold 3 items, so the 4th should fail
try:
    alice.borrow(magazine)
    alice.borrow(dvd)
    print("Alice now has:", alice.borrowed_titles())
    alice.borrow(Book("Clean Code", 4, "R. Martin"))
except ValueError as e:
    print("Could not borrow:", e)

# 3. Returning something that was never borrowed
try:
    bob.return_item(dvd)
except ValueError as e:
    print("Could not return:", e)

# 4. Valid return, with a late fee
try:
    fee = alice.return_item(book, days_late=2)
    print("Alice returned:", book.title, "- late fee: Rs", fee)
except ValueError as e:
    print("Could not return:", e)

# 5. Polymorphism: one loop, no type checks
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

# 6. Encapsulation: __available is private, so read it with is_available()
try:
    print(dvd.__available)
except AttributeError as e:
    print("Direct access failed:", e)
print("Is DVD available?", dvd.is_available())

# 7. Class attribute shared by all objects
print("Total items created:", Book.total_items)
