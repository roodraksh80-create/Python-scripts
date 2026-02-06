p=float(input("enter your principle amount:"))
r=float(input("enter your rate of interest:"))
t=float(input("enter your time of duration:"))
#amount= p*(1+ r/100) ** t
amount2= p* pow(1+r/100,t)
#print(amount,amount2)
ci= (amount2 - p)
print('compound interest', round(ci, ))