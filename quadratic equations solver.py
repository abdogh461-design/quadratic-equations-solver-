import math
a = float(input('enter num a:'))
b = float(input('enter num b:'))
c = float(input('enter num c:'))
d = b**2 - 4*a*c
if d<0:
    print('the equation has no solutions in R')
elif d==0:
    x = -b/(2*a)
    print('the equation has one solution in R:', x)
else:
    x1 = (-b + math.sqrt(d)) / (2*a)
    x2 = (-b - math.sqrt(d)) / (2*a)
    print('the equation has two solutions in R:', x1, 'and', x2)