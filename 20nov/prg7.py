try:
    x = open("students.txt","r")
    s = x.read()
    print("File content - ",s)
except FileNotFoundError:
    print("File not found")