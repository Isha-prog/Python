# taking input and performing arithmetic operations
a=int(input("1 integer"))
b=int(input("2 integer"))
c=int(input("3 integer"))
result=((a+b)*c)
print (result)

#Swapping using third variable
a=int(input("1 integer"))
b=int(input("2 integer"))

c=a
a=b
b=c
print("Now 1 integer :",a)
print("Now 2 integer:",b)
print(f"After swapping a: {a} and b: {b}")

#finding volume 
import math
radius=float(input("Enter radius"))
volume=(4/3)* math.pi*(radius**3)
print(volume)
print(f"{volume:.4}")

#using list
list=["isha",22,"MCA","JUNE"]
print(list)
print(type(list))

#using set
set1={1,2,1,3}
set2={22,"new delhi","riya",22}
print(type(set1))
print(set1)
print(set2)

#using none
myVar=None
print(myVar)
print(type(myVar))

#using dictionary
dict1={"Fruit":'apple',"vegetable":"carrot","Price":120}
print(dict1)
print(type(dict1))
print(dict1["Fruit"])
print(dict1["vegetable"])
print(dict1["Price"])

#using tuple
my_list=[1,2,3,4,5,6,7,8,9]
my_tuple=(1,2,3,4)
print(my_list)
print(my_tuple)
