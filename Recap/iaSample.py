"""
Demo script showing PEP 8 compliant Python code.

This module demonstrates proper Python formatting according to PEP 8 guidelines,
including proper spacing, indentation, and code structure.
"""

# PEP 8 is the Python Enhancement Proposal 8
numbers = [22, 34, 39, 40, 45, 50]
for i in numbers:
    if i % 2 == 0:
        print(f"EVEN number: {i}")
    else:
        print(f"ODD number: {i}")

# The above code follows PEP 8 guidelines for indentation and spacing.
# PEP 8 recommends using 4 spaces per indentation level and proper spacing
# around operators and after commas.
# Following PEP 8 helps improve code readability and maintainability.
# Most Python IDEs and tools like flake8, pylint, and black can automatically
# check and format code according to PEP 8 standards.
