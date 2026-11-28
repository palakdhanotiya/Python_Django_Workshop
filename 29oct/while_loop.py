# display number from 1 to  10

"""a = 1
while(a<11):
    print(a)
    a+=1

a = 10
while(a>0):
    print(a, end =(" "))
    a-=1"""


#print table of given number
"""num = int(input("Enter any number: "))
a = 1
while(a<11):
    res = num * a
    print(num, "*", a , "=" , res)
    a+=1
"""

#print amstrong number or not

"""num = int(input("Enter any number:"))
res = 0
temp = num

while(num != 0):
    a = num % 10
    res = (a**3) + res
    num = num//10
if(temp==res):
    print("Given number is amstrong.")
else:
    print("Given number is not amstrong.")"""



#print sum of givin numbers

"""num = int(input("Enter the limit: "))
a = 1
s = 0
while(a<=num):
    s = s +a
    a += 1
    
print("Sum: ", s) """


# print 3's table

"""n = 0
while(n < 30):
    n+=3
    print(n)"""



# reverse of any digit no.
#palindrom number or not
#leap year or not
year = int(input("Enter a year: "))
if(year%400==0 or year%4==0):
    print("Leap year")
elif(year%100==0):
    print("Not leap year")
else:
    print("not leap year")