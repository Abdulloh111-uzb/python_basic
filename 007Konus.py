import math

v = 0

h = int(input("h:"))
r = int(input("r:"))

v = (1/3) * math.pi * math.pow(r,2) * h


print(f"{v:.2f}")