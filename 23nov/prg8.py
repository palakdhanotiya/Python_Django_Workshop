class product:
    def setdata(self):
        self.code = 101
        self.name = "laptop"
        self.qty = 5
        self.price = 100000
    def display(self):
        print("code = " , self.code)
        print("name = " , self.name)
        print("qty = " , self.qty)
        print("price = " , self.price)
        self.total = self.qty*self.price
        print("total price of total products = " , self.total)

obj =  product()
obj.setdata()
obj.display()
