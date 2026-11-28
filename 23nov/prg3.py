x = 10 #global 
print("outside function x = ",x)
def demo():
    global y
    #y = 20 local 
    print("inside function x = ",x)
    print("inside function y = ",y)

demo()