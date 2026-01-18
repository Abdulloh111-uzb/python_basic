import math

x = float(input("x:"))
y  = float(input("y:"))

if y <= 1.5 and y >= 0.75 * x and y >= -0.75 * x:
    print("Yes")
else:
    print("No")