import math
x = float(input("x:"))
y = float(input("y:"))

f2 = (((1/(x + (2/x ** 2) + (3/x ** 3))) + math.pow(math.e,x ** 2 + 3 * x)) / (math.atan(x + y) + math.fabs(5 + x) ** 2)) - math.cos(y ** 2 + (x ** 2 / 2)) ** 2

print(f"{f2:.2f}")