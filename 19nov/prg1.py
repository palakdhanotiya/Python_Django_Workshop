#student marks processing
students =[]
while True:
    print("1 for add student")
    print("2 for displlay")
    print("0 for exit")
    ch=int(input("Enter your choice:"))
    if(ch==1):
        name = input("Enter Student name:")
        marks=[]
        for x in range(3):
            m = float(input("Enter marks : "))
            marks.append(m)
        total = sum(marks)
        per = total/3
        data1 = {"name":name,
                 "marks":marks,
                 "total":total,
                 "per":per,
                 }
        students.append(data1)
        print("Record added.")
    elif(ch==2):
        if(len(students)==0):
            print("No record found")
        else:
            for x in students:
                print("Name -",x["name"])
                print("Percentage -",x["per"])
    elif(ch==0):
        break
    else:
        print("Invalid choice")
