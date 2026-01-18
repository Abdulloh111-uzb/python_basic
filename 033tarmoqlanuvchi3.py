import math

maks = 0
minn = 0

x = int(input("x:"))
y = int(input("y:"))
z = int(input("z:"))

maks = max(x + y + z, x, y, z)
minn = min((x + y) / 2, x, y, z) ** 2

print("Eng kichik son:",maks)
print("Eng katta son:",minn)