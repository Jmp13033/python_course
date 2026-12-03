# PYTHON FUNCTIONS — IN-CLASS PRACTICE
# Complete each function by replacing pass with your own code.
# Run the file after each exercise to check your work.
# Do not change the test calls. Use return unless asked to print.

# 1. Define a function that prints "Welcome to Python!".
def welcome():
    pass

# 2. Return a greeting containing the person's name.
# Example: greet("Alex") -> "Hello, Alex!"
def greet(name):
    pass

# 3. Return the sum of two numbers.
def add(a, b):
    pass

# 4. Return True if a number is even, otherwise False.
def is_even(number):
    pass

# 5. Return the largest of two numbers using an if statement.
def larger(a, b):
    pass

# 6. Use a for loop to return the total of a list of numbers.
# Do not use sum(). An empty list should return 0.
def calculate_total(numbers):
    pass

# 7. Return the average of a list using calculate_total().
# Return 0 if the list is empty.
def calculate_average(numbers):
    pass

# 8. Return a list of scores that are at least 70.
# Use a loop and append().
def passing_scores(scores):
    pass

# 9. Return a student's name and grade in this format: "Alex: 90".
# The student is a dictionary with keys "name" and "grade".
def student_summary(student):
    pass

# 10. Return "Pass" if the average is at least 70, otherwise "Fail".
# Reuse calculate_average().
def grade_result(scores):
    pass


if __name__ == "__main__":
    welcome()                                      # Welcome to Python!
    print(greet("Alex"))                            # Hello, Alex!
    print(add(5, 3))                                # 8
    print(is_even(8), is_even(7))                    # True False
    print(larger(4, 9))                             # 9
    print(calculate_total([10, 20, 30]))             # 60
    print(calculate_average([80, 90, 100]))         # 90.0
    print(calculate_average([]))                    # 0
    print(passing_scores([60, 70, 95, 50]))          # [70, 95]
    print(student_summary({"name": "Alex", "grade": 90}))  # Alex: 90
    print(grade_result([80, 90, 70]))                # Pass
    print(grade_result([40, 60]))                    # Fail
