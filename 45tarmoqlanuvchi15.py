import math

a = int(input("a:"))
b = int(input("b:"))
c = int(input("c:"))

D  = b ** 2 - 4 * a * c
if D < 0:
    print("No")
else:
    x1 = -b + math.sqrt(D) / 2 * a
    x2 = -b - math.sqrt(D) / 2 * a
    print(f"{x1:.2f}")
    print(f"{x2:.2f}")