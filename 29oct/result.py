#print div on the basics of percentage

name =input("Enter students name: ")
per = float(input("Enter students percentage : "))
if(per>=60):
    print("I division.")
elif(per>=40 and per<=60):
    print("II division.")
elif(per>=23 and per<=40):
    print("III division.")
else:
    print("FAIL.")


print("THANK YOU!")