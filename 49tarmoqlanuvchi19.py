# from math import abs 
a = float(input("a:"))

if a <= -1:
    y = -a - 1
elif -1 <= a <= 0:
    y = a + 1
elif 0<= a <= 1:
    y = -a + 1
else:
    y = a - 1
print(f"{y:.2f}") 