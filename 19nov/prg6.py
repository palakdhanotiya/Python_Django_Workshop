#prg. for read a file
import os
if(os.path.exists("myfile1.txt")):
    x = open("myfile1.txt","r")
    s = x.read()
    print("File content - ",s)
else:
    print("File not found")