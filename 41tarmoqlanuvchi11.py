import math
x =float(input("x:"))
y = float(input("y:"))
z = float(input("z:"))
s = 0
minn = 0
 
if 1 > x and 1 > y and 1 > z:
    minn = min(x,y,z)
    if minn == x:
        print(x = y + z / 2)
    if minn == y:
        print(y = x + z / 2)
    if minn == z:
        print(z = y + x / 2)
else:
    print(x,y,z)
    