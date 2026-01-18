import math

x  = float(input("x:"))
y  = float(input("y:"))

if y >= 1/3 * x - 1/3 and y <= x + 2 and y <= -x and x <= 0:
    print("Yes")
else:
    print("No")