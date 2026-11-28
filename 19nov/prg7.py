# contact book program
contactlist=[]
def addcontact():
    name = input("Enter name : ")
    address = input("Enter address : ")
    mobile = input("Enter emailid : ")
    emailID = input("Enter mobile : ")
    data = {"name": name,
            "address": address,
            "emailID": emailID,
            "mobile": mobile}
    contactlist.append(data)
    print("Contact Added")

def display():
    if(len(contactlist) == 0):
        print("Record not found")
    else:
        print("===Contact List===")
        for x in contactlist:
            print("name - ",x["name"])
            print("address - ",x["address"])
            print("emailID - ",x["emailID"])
            print("mobile - ",x["mobile"])
while True:
    print("press 1 for add details:")
    print("press 2 for display:")
    print("press 0 for exist")
    ch = int(input("Enter a choice: "))
    if(ch==1):
        addcontact()
    elif(ch==2):
        display()
    elif(ch==0):
        break
    else:
        print("invalid choice")