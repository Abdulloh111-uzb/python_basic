import math
x = float(input("x:"))
y = float(input("y:"))


if 0 > x and 0 > y:
    x = math.fabs(x)
    y = math.fabs(y)
    print(x,y)
if 0 > x or 0 > y:
    print(x + 0.5)
    print(y + 0.5)
if x > 0 and y > 0:
    print(x,y)