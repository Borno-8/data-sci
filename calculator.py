def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def mult(x, y):
    return x * y

def div(x, y):
    return x / y

print("===FAST-CALCULATE===")
print("Welcome to this calculator app.")

n1 = int(input("Enter First Number = "))
n2 = int(input("Enter second Number = "))

print("Sum: ", add(n1, n2))
print("Diffrence: ", sub(n1, n2))
print("Product: ", mult(n1, n2))
print("Quotient: ", div(n1, n2))