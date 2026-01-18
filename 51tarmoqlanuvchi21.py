import math

x = float(input("x:"))
y = float(input("y:"))


if -1<= x <= 1 and -2 <= y <= math.fabs(x):
    print("Yes")
else:
    print("No")