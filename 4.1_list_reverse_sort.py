"""Exercise 4.1 — Reordering without losing the original (homework)

WHAT THE PROGRAM MUST DO
    Starting from the list you built in exercise 4.0, display it in four different
    orders, and prove at the end that the original list has not been damaged.

ANSWER THESE FIRST, in comments at the top of your file
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. Which four orders did you choose, and in which of them is your original list
       modified rather than copied?

WHAT THE AI CANNOT KNOW
    That your original must survive. Some ways of reordering a list change it in place,
    others return a new one. Find out which is which, and say so in your comments.
    That distinction is the entire exercise.

CHECK IT YOURSELF
    The last line of your program must display the original list. Compare it, item by
    item, with what you wrote in 4.0. If it has moved, your program is wrong even
    though it ran.

DELIVERABLE
    This file, with your comments and your code.
"""

# 1. In:
# The marketing campaign budget list from exercise 4.0.

# 2. Process:
# The program creates four different orders of the list.
# Some methods create a new list, while sort() changes the list in place.

# 3. Out:
# Four different orders of the marketing budgets and the original list at the end.

# 4. My four orders, and which ones modify the original:
# Ascending order using sorted() - creates a new list and does not modify the original.
# Descending order using sorted(reverse=True) - creates a new list and does not modify the original.
# Reverse order using reversed() - creates a new list and does not modify the original.
# In-place descending order using sort(reverse=True) - modifies the list it is used on.


# Your code below

marketing_budgets = [300, 500, 450, 700, 250, 600, 400, 800]

# Save a copy of the original list
original_budgets = marketing_budgets.copy()

# Order 1: Ascending
ascending = sorted(marketing_budgets)
print("1. Ascending:", ascending)

# Order 2: Descending
descending = sorted(marketing_budgets, reverse=True)
print("2. Descending:", descending)

# Order 3: Reversed
reversed_budgets = list(reversed(marketing_budgets))
print("3. Reversed:", reversed_budgets)

# Order 4: In-place sorting on a copy
in_place_budgets = marketing_budgets.copy()
in_place_budgets.sort(reverse=True)
print("4. In-place descending:", in_place_budgets)

# Check that the original list has not changed
print("Original list:", marketing_budgets)