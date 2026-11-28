try:
    student = (10,20,30,)
    #print(student.append(40))
except AttributeError:
    print("Attribute error")
else:
    a = list(student)
    a.append(40)
    student = tuple(a)
    print(student)
finally:
    print("program ends here")