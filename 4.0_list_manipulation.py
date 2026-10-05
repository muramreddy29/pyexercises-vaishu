"""Exercise 4.0 — Working with a list

WHAT THE PROGRAM MUST DO
    Build a list of at least eight items, then display: the whole list, one item of your
    choice, the list sorted, and something computed from it.

ANSWER THESE FIRST, in comments at the top of your file
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. What is your list about, and what did you compute from it? Why is that number
       interesting?

WHAT THE AI CANNOT KNOW
    The content of your list. It must come from your own field: marketing channels,
    campaign names, product references, cities you operate in, monthly budgets. Not
    fruit, not "item1, item2, item3".

    Keep this file. Exercise 5.1 and exercise 6.0 both reuse the list you build here.

CHECK IT YOURSELF
    If you computed an average, a total or a maximum, work it out by hand on three of
    your items first, then check your program agrees on those three.

DELIVERABLE
    This file, with your comments and your code.
"""

# 1. In:
# A list of eight marketing campaign budgets in euros.

# 2. Process:
# The program displays the list, displays one budget, sorts the budgets,
# and calculates the total marketing budget.

# 3. Out:
# The complete list, one selected budget, the sorted list, and the total budget.

# 4. What my list is about, and what I computed from it:
# My list contains budgets for different marketing campaigns.
# I computed the total budget because it shows how much money is planned
# for all the campaigns combined.


# Your code below

marketing_budgets = [300, 500, 450, 700, 250, 600, 400, 800]

# Display the whole list
print("Marketing campaign budgets:", marketing_budgets)

# Display one item of my choice
print("One campaign budget:", marketing_budgets[2])

# Display the sorted list
print("Budgets sorted:", sorted(marketing_budgets))

# Compute the total budget
total_budget = sum(marketing_budgets)
print("Total marketing budget:", total_budget)

# Check the first three items by hand:
# 300 + 500 + 450 = 1250
first_three_total = sum(marketing_budgets[:3])
print("Total of the first three budgets:", first_three_total)
