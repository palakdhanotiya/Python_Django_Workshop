#prg. for arthmetic operations

print("Enter 1 for sum.")
print("Enter 2 for sub.")
print("Enter 3 for mul.")
print("Enter 4 for div.")

ch = int(input("Enter yours choice: "))
num1 = float(input("Enter yours firat number: "))
num2 = float(input("Enter yours second number: "))

if(ch==1):
    sum = num1 +num2
    print("Sum of given numbers: ",sum)
elif(ch==2):
    sub = num1 - num2
    print("Subraction of given numbers: ",sub)
elif(ch==3):
    mul = num1 * num2
    print("Multiplication of given numbers: ",mul)
elif(ch==4):
    div = num1 / num2
    print("Division of given numbers: ",div)
else:
    print("Faild to detected choice.")