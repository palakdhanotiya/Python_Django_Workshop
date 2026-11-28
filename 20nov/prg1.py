#prg. for excSppption handling
try:
    n = 5 
    #res = n/0
    res = n/2
    print(res)
except ZeroDivisionError:
    print("No.must be > zero")
print("Test Program.")