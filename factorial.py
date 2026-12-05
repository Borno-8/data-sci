def recur_factorial(n):
    if n == 1:
        return n
    else:
        return n*recur_factorial(n-1)

num = int(input("Enter any number: "))

if num < 0:
    print("Undefined")
elif num == 0:
    print("Factorial for 0: 1")
else:
    print("Factorial for", num, ":", recur_factorial(num))