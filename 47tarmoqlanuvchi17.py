import math
x = float(input("x:"))
if x <= 0:
    f = 0
elif 0 < x <= 1:
    f = x
elif 1 < x <= 2:
    f = 1
else:
    f = -2 * x + 5
print(f"{f:.2f}")