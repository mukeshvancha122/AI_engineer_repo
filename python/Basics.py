print("Hello world!")

def add(x, y):
    """This function adds two numbers"""
    return x+y

def subtract(x, y):
    """This function subtracts two numbers"""
    return x-y

def multiply(x, y):
    """This function multiplies two numbers"""
    return x*y

a, b= map(int,(input("Enter the numbers").split()))
addition= add(a, b)
subtraction= subtract(a, b)
multiplication= multiply(a, b)

print("Addition c:", addition)
print("Addition c:", subtraction)
print("Addition c:", multiplication)


