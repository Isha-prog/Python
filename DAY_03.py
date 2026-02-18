 # value update
num1=4
num2=num1+1
num1=2
print(num1,num2)

# comma seperated allocation
num1,num2=2,6
num1,num2=num2,num1+num2
print(num1,num2)

#annual interest rate
P=float(input("Enter principal amount"))
R=float(input("Enter rate"))
T=float(input("Enter time"))
A=P*(1+(R/100))**T
print(f"{A:.2f}")

#BMI
weight=float(input("Enter weight"))
height=float(input("Enter height"))
BMI=weight/(height**2)
print(BMI)