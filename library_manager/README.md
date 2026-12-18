# Library Manager - Reflection

**Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?**
LibraryItem is abstract because a generic item has no daily rate of its own, so it only exists as a parent for Book, Magazine and DVD. If DVD forgets late_fee(), Python raises a TypeError as soon as you try to create a DVD, so the missing method is caught before any late fee is calculated.

**What happens when you read item.__available from outside the class, and why do we use is_available() instead?**
Reading item.__available from outside raises an AttributeError, because Python renames private names inside the class, so the outside code cannot see that attribute. We use is_available() to read the value safely, and the state can only be changed through mark_borrowed() and mark_returned(), so the availability can never be set incorrectly from outside.

**What is the difference between LibraryItem.total_items and self.title?**
LibraryItem.total_items is a class attribute shared by every item, and it counts how many items have been created in total. self.title is an instance attribute, so each item has its own title stored on that object.
