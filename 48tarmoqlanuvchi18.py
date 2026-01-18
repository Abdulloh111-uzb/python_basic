a = float(input("a:"))
if a < 0:
    y  = -a
elif a < 2:
    y = 0
else:
    y = -a ** 2
print(f"{y:.2f}")
