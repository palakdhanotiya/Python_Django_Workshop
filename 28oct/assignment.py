#1. WAP to calculate area of circle, rectangle, and square
"""r = float(input("Enter radius of circle: "))
l = int(input("Enter length of rectangle: "))
b = int(input("Enter breath of rectangle: "))
s = int(input("Enter area of sqaure: "))

r = 3.14*r*r
a = l*b
s = s*s

print("Area of circle is : ",r)
print("Area of rectangle is : ",a)
print("Area of square is : ",s) """


#2. WAP to find max among 3 numbers using if ladder?
"""
num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))
num3 = int(input("Enter number 3: "))

if num1 >= num2 and num1 >= num3:
    print("Number 1 is greatest.")
elif num2 >= num1 and num2 >= num3:
    print("Number 2 is greatest.")
else:
    print("Number 3 is greatest.")
"""

#3. WAP to reverse 3 digits in number?

"""num = int(input("Enter a 3-digit number: "))
rev = 0
while num > 0:
    digit = num % 10k[[]]
    rev = rev * 10 + digit
    num = num // 10
print("Reversed number is: ", rev)
"""

#4. WAP to find middle among 3 numbers?

"""num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))
num3 = int(input("Enter number 3: "))

if (num1 >= num2 and num1 <= num3) or (num1 <= num2 and num1 >= num3):
    print("Number 1 is the middle number.") 
elif (num2 >= num1 and num2 <= num3) or (num2 <= num1 and num2 >= num3):
    print("Number 2 is the middle number.")
else:
    print("Number 3 is the middle number.")"""


#5. WAP to calculate profit and loss with cost price and selling price?
"""cp = float(input("Enter cost price: "))
sp = float(input("Enter selling price: "))

if sp > cp:
    profit = sp - cp
    print("Profit is: ", profit)
elif cp > sp:
    loss = cp - sp
    print("Loss is: ", loss)
else:
    print("No profit, no loss.")"""
