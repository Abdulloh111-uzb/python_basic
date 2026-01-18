import math

x = float(input("x:"))
y = float(input("y:"))

if y <= - 2 * x + 1 and y <= 2 * x + 1 and y >= 2 * x - 1 and y >= -2 * x -1:
    print("Yes")
else:
    print("No")