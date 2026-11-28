x = open("students.txt","w")
x.writelines(["abc","xyz","pqr"])
print("File created")
x.close()