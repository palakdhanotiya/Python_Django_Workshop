class product:
    def setdata(self, a, b, c ,d):
        self.code = a
        self.name = b
        self.qty = c
        self.price = d
    def display(self):
        print("                            code = " , self.code)
        print("                            name = " , self.name)
        print("                            qty = " , self.qty)
        print("                            price = " , self.price)
        self.total = self.qty*self.price
        print("              total price of total products = " , self.total)

obj =  product()
obj.setdata(101,"laptop", 2 , 200000)
obj.display()

print("==================================================")

obj =  product()
obj.setdata(102,"computer", 2 , 500000)
obj.display()