"""Exercise 2.1 — Transforming text (homework)

WHAT THE PROGRAM MUST DO
    Ask the user for a sentence, then display four different transformations of it.

ANSWER THESE FIRST, in comments at the top of your file
    1. What goes in?
    2. What happens to it?
    3. What comes out?
    4. Which four transformations did you choose, and in what situation would each of
       them be useful? One line each.

WHAT THE AI CANNOT KNOW
    Your four transformations. Pick them yourself. Open ../examples/strings/string_methods.py
    to see what is available, then choose, then justify.

    A transformation that produces the same thing as another one does not count as two.

CHECK IT YOURSELF
    Run it with a sentence that has spaces at both ends and a capital in the middle.
    For each of your four results, say in a comment whether it is what you expected.

DELIVERABLE
    This file, with your comments and your code.
"""

# 1. In:A sentence entered by the user.
# 2. Process:The program applies four different string transformations to the sentence.
# 3. Out:Four transformed versions of the sentence.
# 4. My four transformations, and when each is useful:
# strip() - removes extra spaces at the beginning and end of a sentence.
# upper() - converts all letters to uppercase, useful for headings or emphasis.
# lower() - converts all letters to lowercase, useful for consistent text comparison.
# replace() - replaces one piece of text with another, useful for editing text.


# Your code below
sentence = input("Enter a sentence: ")

# Transformation 1: remove spaces at the beginning and end
result1 = sentence.strip()
print("1. Strip:", result1)

# Transformation 2: convert to uppercase
result2 = sentence.upper()
print("2. Uppercase:", result2)

# Transformation 3: convert to lowercase
result3 = sentence.lower()
print("3. Lowercase:", result3)

# Transformation 4: replace spaces with hyphens
result4 = sentence.replace(" ", "-")
print("4. Replace spaces:", result4)