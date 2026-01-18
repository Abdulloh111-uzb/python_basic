import math


a = int(input("a:")) 
b = int(input("b:"))
h = int(input("h:"))

R=a/2; r=b/2; h=9
l = math.sqrt((R-r)**2 + h*h)
S = math.pi*(R+r)*l + math.pi*(R*R + r*r)
print(f"{S:.2f}")