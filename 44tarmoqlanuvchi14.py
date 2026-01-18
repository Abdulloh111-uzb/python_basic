import math
x = int(input("x:"))
y = int(input("y:"))
z = int(input("z:"))
if x + y > z and x + z > y and y + z > x:
    print("Yes")
else:
    print("No")