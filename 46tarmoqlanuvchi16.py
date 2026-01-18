import math
a = float(input("a:"))
# Mana to‘g‘ri boshlanishi:

# a = float(input())

if a < 0:
    y = -1 / a ** 2
elif a < 2:
    y = a ** 2
else:
    y = a
print(f"{y:.2f}")