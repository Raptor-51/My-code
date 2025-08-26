# Write a python function to print first n lines of the following star pattern
# Function to print star pattern
#  *  
#  * *  
#  * * *  
...

def print_star_pattern(n):
    # Outer loop runs from 1 to n (inclusive)
    for i in range(1, n + 1):
        # Inner loop prints stars equal to the current row number
        for j in range(1, i + 1):
            print("*", end=" ")  # Print * with space, stay on same line
        print()  # Move to the next line after each row

# Call the function with n = 3
print_star_pattern(3)


# for reversing the pattern

def pattern(n):
    if n == 0:
        return
    print("* " * n)  # Print stars for the current row
    pattern(n - 1)  # Recursive call to print the next row

pattern = int(input("Enter the number of lines for the star pattern: "))
if pattern <= 0:
    print("Please enter a positive number.")
else:
        print("Star pattern:")
        print_star_pattern(pattern)  # Call the function to print the pattern