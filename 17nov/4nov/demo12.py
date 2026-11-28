#prg. for count no. of word
s = input("Enter any string : ")
print(s)
words = s.split(" ")
print(words)
#print(len(words))
count = 0
for x in words :
    count+=1
print("total words:", count)

charcount = 0
for x in words:
    charcount+=len(x)
print("total charcter: ", charcount)