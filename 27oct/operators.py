#--------------------Program for Arithmetic Operators-------------------#

"""a = 2
b = 5
print ("Given numbers a =", a, ", and b =", b)
print ( "sum of a and b =", a+b)
print ("subtraction of a and b =", a-b)
print ("Multiplication of a and b =", a*b)
print ("Division of a and b =", a/b)
print ("Modulus of a and b =", a%b)



#exponentiation of a and b
c = a**b
print ("Exponentiation of a and b =", c)

# float division
d = a//b
print ("Float Division of a and b =", d)

#type () function 

aa = 12
bb = 12.1
cc = "abc123*"
dd = False
ee = None 
ff = 5j
print ("Given number aa =", aa)
print("type =", type(aa))
print ("Given number bb =", bb)
print("type =", type(bb))
print ("Given number cc =", cc)
print("type =", type(cc))
print ("Given number dd =", dd)
print("type =", type(dd))
print ("Given number ee =", ee)
print("type =", type(ee))
print ("Given number ff =", ff)
print("type =", type(ff))


#input function
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ") 
print(first_name, last_name)

num1 = int(input("Enter num1 :"))
num2 = int(input("Enter num2 :"))
print("sum of num1 and num2 =", num1+num2) 


#float to int comptaiable
n = 21.1
print(n)
m = int (n)
print(m)"""




#--------------------Program for Assignment Operators-------------------#

a = 10
print("given number a is ", a)

a += 20
print("after assignemnet operator (+=) a is ",a)

a-= 5
print("after assignment operator (-=) a is ",a)

a*= 5
print("after assignment operator (*=) a is ",a)

a/= 5
print("after assignment operator (/=) a is ",a)

a%= 2
print("after assignment operator (%=) a is ",a)

a**= 3
print("after assignment operator (**=) a is ",a)

a//= 4
print("after assignment operator (//=) a is ",a)


#------------reverse of two digit (65-> 56) using assigemnet operator-------------------#

n = 65
n = (n%10) * 10 + (n//10)
print(n)
