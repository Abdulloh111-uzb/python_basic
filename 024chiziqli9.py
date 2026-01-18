# 2.Chiziqli9 masala no'mer 24


import math


W1 = 0

a = int(input("a:"))
b = int(input("b:"))
c = int(input("c:"))
x = float(input("x:"))


W1 = 0.75 + ((8.2 * math.pow(x,2) + math.sqrt(math.fabs(math.pow(x,3) + 3 * x) + math.cos(x - 2))) / ((a/4) + (b/3) + (c/2) + 1))

print(f"{W1:.2f}")