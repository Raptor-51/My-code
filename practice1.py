# Write a program using function to find greatest of three numbers 

def find_greatest(a,b,c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
    
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
greatest = find_greatest(a, b, c) # function call
print(f"The greatest number among {a}, {b}, and {c} is: {greatest}")
