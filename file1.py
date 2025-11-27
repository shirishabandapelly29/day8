km=float(input("enter distance in km:"))
miles=km*0.621371
print("miles",miles)

kg=float(input("enter weight in kg:"))
pounds=kg*2.20462
print("pounds",pounds)

p=float(input("enter principle amount:"))
t=float(input("enter time (in years):"))
r=float(input("enter rate:"))
si=p*t*r/100
print("simple interest",si)

p=float(input("enter loan amount:"))
R=float(input("enter rate:"))
n=float(input("enter months:"))
r=R/12/100
EMI=(p*r*(1+r)**n)/((1+r)**n-1)
print("EMI",EMI)

weight=float(input("enter the weight:"))
height=float(input("enter the height:"))
bmi=weight/(height**2)
print("bmi",bmi)

s="shirisha"
print(s(-3))
print(len(s))
print("hello"+s)
print(s*3)
print(s.upper)