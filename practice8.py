# write a python function to print multiplication table of a number 

def multiplication_table(n):
    # Loop through numbers 1 to 10
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")  # Print the multiplication result
        
# Take user input for the number
n = int(input("Enter a number to print its multiplication table: "))
if n <= 0:
    print("Please enter a positive number.")
else:
    print("Multiplication table:")
    multiplication_table(n)