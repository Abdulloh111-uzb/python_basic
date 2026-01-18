# 1.TT masala no'mer 25
import math
TT = 0

a = int(input("a:"))
x = float(input("x:"))


TT = ((math.sqrt(x - 1) + math.sqrt(x +2) + math.log10(math.sqrt(a * math.pow(x,2)) + 2)) / (math.sqrt(math.sqrt(x + 2) + math.sqrt(x + 24) + math.pow(x,5))))

print(f"{TT:.2f}")






# print(W1)



# import math

# a = int(input("a:"))
# b = int(input("b:"))
# c = int(input("c:"))
# d = int(input("d:"))
# x = float(input("x:"))


# y2 = 0

# y2 = ((a * math.pow(x,2) + b * x + c) / (x * math.pow(a,3) + math.pow(a,2) + math.pow(a,b-c))) + (math.cos(math.fabs((a * x + b) / (c * x + d + math.pow(2,c)))))


# print(y2)
