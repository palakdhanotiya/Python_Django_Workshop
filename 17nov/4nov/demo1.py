s = "abc123"
print(type(s))
print(s)

#for in loop with string
for x in s:
    print(x)

#for in loop with rnge function
for i in range(0, len(s)):
    print("index-", i, "data-",s[i])