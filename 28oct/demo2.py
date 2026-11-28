per=int(input("Enter your percentage : "))
yr=int(input("Enter passing year : "))

#res =(per>=75 and yr==2024)
res = not(per>=75 or yr==2024)
#res =(per>=75 or yr==2024)
print(res)