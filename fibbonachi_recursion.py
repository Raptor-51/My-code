# Recursive function to calculate nth Fibonacci number
def fibonacci(n):
    # Base cases: 0th and 1st terms
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        # Recursive case: F(n) = F(n-1) + F(n-2)
        return fibonacci(n - 1) + fibonacci(n - 2)

# Take input
terms = int(input("Enter how many Fibonacci terms you want: "))

# Validity check
if terms <= 0:
    print("Please enter a positive number.")
else:
    print("Fibonacci series:")
    for i in range(terms):
        print(fibonacci(i), end=' ')  # Print each term with a space and function call is here 




# Iterative approach to calculate nth Fibonacci number


def fibonacci_series(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b

terms = int(input("Enter number of terms: "))
if terms <= 0:
    print("Please enter a positive number.")
else:
    fibonacci_series(terms)
