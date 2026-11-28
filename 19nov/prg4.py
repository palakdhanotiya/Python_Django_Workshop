#prg. for creatinga file
fp = open("myfile1.txt","a")
data = """python is programming language. its provides no of modules,which can be added as per out program needs."""

fp.write(data)
print("file created")
fp.close()
print("File status :",fp.closed)