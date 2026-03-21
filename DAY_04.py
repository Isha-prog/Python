# adding integer
num1=10
num2=20.5
num3=num1+num2
print(num3)
print(type(num3))

#concating string
s1="hello"
s2="world"
s3=s1+" "+s2
print(s3)

#print string n times 
s1="hello "
s2=s1*4
print(s2)

#using format
s="My name is {} I am {} years old.".format("isha","22")
print(s)

#using in and not in operator
s="GeeksForGeeks"
print("Geeks" in s)
print("GFG" not in s)

#List
a=[1,'hello',3.14,True]
b=['apple','mango','banana']
c=[1,2,3,4]
print(a)
print(b)
print(c)

#using list constructor
a=list((1,2,3,'isha',4,5))
print(a)
b=list("GFG")
print(b)

#print list elements n times
a=[2]*5
b=[0]*7
print(a)
print(b)

#use append, extend ,clear
a=[]
a.append(10)
print("After append(10):",a)
a.insert(0,5)
print("After insert(0,5):",a)
a.extend([6,7,8])
print("After extend([6,7,8]):",a)
a.clear()
print("After clear():",a)

#update element in list
a=[10,20,30,40,50]
a[1]=25
print(a)


#remove pop del operation
a=[10,20,30,40,50]
a.remove(30)
print("After remove(30):",a)
popped_val=a.pop(1)
print("Popped element:",popped_val)
print("After pop(1):",a)
del a[0]
print("After del[0]:",a)

#traverse using for loop
a=['apple','mango','banana','cherry']
for item in a:
 print(item)

 #nested list
 matrix=[[1,2,3],
        [4,5,6],
        [7,8,9]]
print(matrix[1][2])
print(matrix)

 #list comprehension
squares=[x**2 for x in range(1,6)]
print(squares)

#slicing
a=[1,2,3,4,5,6,7,8,9]        
#get elements from index 1 to 4(excluded)
print(a[1:4])

a=[1,2,3,4,5,6,7,8,9] #print all elements using slice
print(a[0:9:2])
print(a[::])
print(a[:])

a=[1,2,3,4,5,6,7,8,9]
print(a[2:])
print(a[:5])
print(a[2:5])

a=[1,2,3,4,5,6,7,8,9]  #out of bound slicing
print(a[7:15])

a=[1,2,3,4,5,6,7,8,9]   #negative slicing
b=a[-2:]
print(b)
c=a[:-3]
print(c)
d=a[-4:-1]
print(d)

a=[1,2,3,4,5,6,7,8,9] #reverse a list
print(a[::-1])

tup=(1,2,3,4,5)
print(tup[1])
print(tup[4])
print(tup)
#tup[1]=100  #updating element in tuple
print(type(tup))

#concatenation of tuple
tup1=(0,1,2,3)
tup2=('python','geek')
tup3=(tup1+tup2)
print(tup3)

#tuple slicing
tup=(1,2,3,4,5)
print(tup[1:5])
<<<<<<< HEAD
=======

#negative indexing in tuple
tup=(1,2,3,4,5)
b=tup[-2:]
print(b)
>>>>>>> master
