# Conditional statements determine which code runs
# based on whether a condition is True or False.

x = 3
y = 50

# Comparison operators (==, !=, >, <, >=, <=)
# Used to compare values.

# Simple if
print("Simple if:")
if x > y:
    print(f"{x} is greater than {y}")

# If/else
print("\nIf/else:")
if x > y:
    print(f"{x} is greater than {y}")
else:
    print(f"{x} is less than or equal to {y}")

# If/elif/else
print("\nIf/elif/else:")
if x > y:
    print(f"{x} is greater than {y}")
elif x == y:
    print(f"{x} is equal to {y}")
else:
    print(f"{x} is less than {y}")

# Nested if
print("\nNested if:")
if x > 2:
    if x <= 10:
        print(f"{x} is greater than 2 and less than or equal to 10")


# Logical operators (and, or, not)
# Used to combine or reverse conditions.

# and - Both conditions must be True
print("\nLogical operator: and")
if x > 2 and x <= 10:
    print(f"{x} is greater than 2 and less than or equal to 10")

# or - At least one condition must be True
print("\nLogical operator: or")
if x > 2 or x <= 10:
    print(f"{x} is greater than 2 or less than or equal to 10")

# not - Reverses the result of a condition
print("\nLogical operator: not")
if not (x == y):
    print(f"{x} is not equal to {y}")


# Membership operators (in, not in)
# Used to check whether a value exists in a collection.

numbers = [1, 2, 3, 4, 5]

# in
print("\nMembership operator: in")
if x in numbers:
    print(f"Is {x} in numbers?", x in numbers)

# not in
print("\nMembership operator: not in")
if x not in numbers:
    print(f"Is {x} not in numbers?", x not in numbers)


# Identity operators (is, is not)
# Used to check whether two variables refer to the same object.

# is
print("\nIdentity operator: is")
if x is y:
    print(f"Are {x} and {y} the same object?", x is y)

# is not
print("\nIdentity operator: is not")
if x is not y:
    print(f"Are {x} and {y} different objects?", x is not y)
