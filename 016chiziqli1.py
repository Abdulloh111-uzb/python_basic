import math

c1 = 0

x = float(input("x:"))
y = float(input("y:"))

c1 = ((x + y) / (math.pow(y,2) + math.fabs((math.pow(y,2) + 2) / (x + (math.pow(x,3)/5))))) + (math.pow(math.e,y + 2))

print(f"{c1:.2f}")
