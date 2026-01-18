import math

x  = float(input("x:"))
y  = float(input("y:"))

if x ** 2 + y ** 2 <= 1 and y <= x/2:
    print("Yes")
else:
    print("No")