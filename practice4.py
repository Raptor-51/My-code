# Recursive function to find the sum of the first n natural numbers

def sum_of_natural_numbers(n):
    # Base case: if n is 1, return 1 (smallest natural number)
    if n == 1:
        return 1
    else:
        # Recursive case: add current number to sum of numbers before it
        return n + sum_of_natural_numbers(n - 1)

# Take user input
n = int(input("Enter a positive integer: "))

# Check if the number is valid (natural number starts from 1)
if n < 1:
    print("Please enter a positive integer.")
else:
    # Call the recursive function and store result
    result = sum_of_natural_numbers(n)
    # Display the result
    print(f"The sum of the first {n} natural numbers is: {result}")
