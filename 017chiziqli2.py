import math

f1 = 0

x = float(input("x:"))
y = float(input("y:"))

f1 = ((2 * math.tan(x + (math.pi / 6))) / ((1/3) + math.cos(y + math.pow(x,2)) * math.cos(y + math.pow(x,2)))) + (math.log(x**2 + 2, 2))

print(f"{f1:.2f}")