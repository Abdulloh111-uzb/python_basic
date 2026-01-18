import math
a = float(input("a:"))
b = float(input("b:"))
c = float(input("c:"))
d = float(input("d:"))

if a <= b<= c <= d:
    maxx = max(a,b,c,d)
    if maxx == a:
        a = b,c,d
        print(b,c,d)
    if maxx == b:
        b = a,c,d
        print(a,c,d)
    if maxx == c:
        c = a,b,d
        print(a,b,d)
    if maxx == d:
        d = a,b,c
        print(a,b,c)
    # print(a = maxx , b = maxx , c = maxx , d = maxx)
else:
    minn = min(a,b,c,d)
    if minn == a:
        a = b,c,d
        print(b,c,d)
    if minn == b:
        b = a,c,d
        print(a,c,d)
    if minn == c:
        c = a,b,d
        print(a,b,d)
    if minn == d:
        d = a,b,c
        print(b,c,a)
    # print(a = minn , b = minn , c = minn , d = minn)