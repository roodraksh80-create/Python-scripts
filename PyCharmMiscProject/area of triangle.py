a=float(input('Enter first side:'))
b=float(input('Enter your second side:'))
c=float(input('Enter your third side:'))
s= a+b+c / 2
area= s*(s-a)*(s-b)*(s-c) ** 0.5
print('area of the traingle',round(area, 2))

