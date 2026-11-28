#dynamic set
s1 = set()
print(type(s1))
n = int(input("Enter the limit: "))
for i in range(0,n):
    data = int(input("Enter the data: "))
    s1.add(data)
print(s1)