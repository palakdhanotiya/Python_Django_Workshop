"""for i in range(1,3):
    for j in range(1,3):
        print("*", end =(" "))
    print()"""

"""for i in range(1,3):
    for j in range(1,3):
        print(i, end =(" "))
    print()"""

"""for i in range(1,3):
    for j in range(1,3):
        print(j, end =(" "))
    print()"""

"""for i in range(1,4):
    for j in range(1,i+1):
        #print("*", end =(" "))
        #print(j, end =(" "))
        print(i, end =(" "))
    print()"""

"""n = int(input("Enter the limit:"))
for i in range(n,0,-1):
    for j in range(1,i+1):
        print("*", end =(" "))
        #print(j, end =(" "))
        #print(i, end =(" "))
    print()"""

"""n = int(input("Enter the limit:"))
temp = 1
for i in range(1, n+1):
    for j in range(1,i+1):
      print(temp, end =" ")
      temp+=1
    print()"""


#-------------for space-----------
n = int(input("Enter the limit:"))
temp = 1
for i in range(1, n+1):
    #for space
    for k in range(n, i, -1):
       print(end = " ")
    for j in range(1,i+1):
      #print("*", end = " ")
      #print(i, end = " ")
      print(j, end = " ")
    print()