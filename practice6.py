# Write a program using function to convert inches to centimeters

def inches_to_centimeters(inches):
    return inches * 2.54

n = float(input("Enter length in inches: "))
result = inches_to_centimeters(n)  # function call to store the result
print(f"The length in centimeters is: {result:.2f}")  # formatted output for better readability

print(f"the corresponding value in cm is {inches_to_centimeters(n)}")  # direct function call in f-string for inline output