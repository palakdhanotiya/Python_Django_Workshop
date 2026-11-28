#remove duplicats from list
a = [11,11,12,13,14,14,15,16,16,17,17]
print(a)
x = list(dict.fromkeys(a))
print(x)
print(type(x))