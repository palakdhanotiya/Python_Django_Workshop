for i in range(1,11):
    if(i == 6):
        continue
    print(i, end =(" "))
print("\nLoop skips at i = 6.")

for i in range(1,11):
    if(i == 6 or i ==9 or i==2):
        continue
    print(i, end =(" "))
print("\nLoop skips at i = 6, i = 9, and i = 2.")