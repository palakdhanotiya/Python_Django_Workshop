#string with membershipp op
s = "python is a programing language"
search = input("enter a string:")
res = search in s 
print(res)
if(res):
    print("found")
else:
    print("not found")