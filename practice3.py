# How do you prevent a python print() function from printing a new line at the end of the output? 

"""In Python, the print() function adds a newline character (\n) at the end of the output by default. To prevent it from printing a new line, you can change the value of the end parameter. 
By setting end='' (an empty string) or any other custom string, you can control what is printed at the end instead of the default newline."""

# Example:
print("Hello, World!", end='')  # This will not print a new line at the end
print(" This is on the same line.")

# Python program to show how end parameter works in print()

print("a")                  # Default behavior: goes to new line
print("b", end='')          # Prints 'b' without new line
print("c")                  # Prints 'c' right after 'b', then new line
print("d", end=' ')         # Prints 'd' with a space, no new line
print("e")                  # Prints 'e' after 'd ', then new line

# output:
# Hello, World! This is on the same line.
# a
# bc
# d e
