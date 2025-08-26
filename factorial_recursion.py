# Recursive function to calculate factorial of a number
def factorial(n):
    # Base case: factorial of 1 is 1
    if n == 1:
        return 1
    else:
        # Recursive case: multiply n with factorial of (n - 1)
        return n * factorial(n - 1)

# Input from user
num = int(input("Enter a positive integer: "))

# Validity check
if num < 1:
    print("Please enter a positive integer.")
else:
    result = factorial(num)
    print(f"The factorial of {num} is: {result}")
