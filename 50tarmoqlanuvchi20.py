import math

x = float(input("x:"))
y = float(input("y:"))
if y >= -1 and y <= 3*x + 2 and y <= -3 * x + 2:
    print("Yes")
else:
    print("No")
