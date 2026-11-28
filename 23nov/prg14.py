class a:
    def seta(self):
        #n = int(input(print("Enter a : ")))
        self.a = 100
        return(self.a)

class b(a):
    def setb(self):
        #m = int(input(print("Enter b : ")))
        self.a = a.seta(self)
        self.b = 200
        return("Addition of given numbers : ", self.a + self.b)

class sum(b):
    def display(self):
        self.s = b.setb(self)
        self.avg = self.s/2
        print("Avrege : ",self.avg)

obj = sum()
obj.display()