import math

a = int(input("a:"))
b = int(input("b:"))
c = int(input("c:")) 

if a>=b>=c:
    print("Sonlarni ikkilangani:",a * 2,b * 2,c * 2)
else:
    print("Sonlarni modullari bilan almashtirilgani:",abs(a),abs(b),abs(c))

