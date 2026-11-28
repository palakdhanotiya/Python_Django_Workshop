n = int(input("Enter the limit:"))
a = 0
b =1
print("Fibonacci series is:")
print(a,b)
for i in range(1, n+1):
    c = a+b
    print(c, end=(" "))
    a = b 
    b = c