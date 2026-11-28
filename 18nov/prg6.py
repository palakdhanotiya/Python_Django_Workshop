import time

sec = time.time()
"""print("seconds - ",sec)
print(time.localtime(sec))
print(time.gmtime(sec))
print(time.ctime(sec))"""

#x = time.strftime("%a")
#x = time.strftime("%A")
#x = time.strftime("%d")
#x = time.strftime("%m")
#x = time.strftime("%y")
#x = time.strftime("%Y")
x = time.strftime("%A , %d-%m-%y")


print(x)