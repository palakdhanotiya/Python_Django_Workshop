n = int(input("Enter any number: "))                            #4
found = 0                                                       #prime no.
for i in range(2,n):
    if(n%i == 0):                                               #4%2==0
        found = 1                                               #not prime no.
        break
if(found==1):
    print(n, "is not a prime number.")
else:
    print(n, "is a prime number.")