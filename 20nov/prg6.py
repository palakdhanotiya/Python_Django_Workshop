#prg. for excppption handling
try:
    n = 5 
    m = int(input("Enter a number: "))
    res = n/m
    print(res)
except ZeroDivisionError:
    print("No.must be > zero")
else:
    print("Division is successful")
    print("Result is:", res)
finally:
    print("Program end here...")
print("Test Program.")