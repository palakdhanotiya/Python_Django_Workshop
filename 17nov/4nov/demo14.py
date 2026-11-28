# change string immutable to mutable
#using join() method
s ="heloo"
list1 = list(s)
list1[0]="x"
#newstr="".join(list1)
#print(newstr)
s = "".join(list1)
print(s)


#using replace()
newstr= s.replace("x","h")
print(newstr)