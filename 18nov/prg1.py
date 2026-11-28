# 6. arbitary arguments list function
def addition(*x):
    print(type(x))
    print(sum(x))

addition(10)
addition(10,20,30)
addition(10,20)
addition(10,20,30,40)