# Write a program using function to convert temperature from Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

f = float(input("Enter temperature in Celsius: "))
print(f"The temperature in Fahrenheit is: {celsius_to_fahrenheit(f)}")  # function call is getting directly called because of celsius_to_fahrenheit


# EASY ONE : 

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

f = float(input("Enter temperature in Celsius: "))
result = celsius_to_fahrenheit(f)      # function call because we want to store the result 
print(f"The temperature in Fahrenheit is: {result:.2f}")
