class product:
    #parameterize constructor
    def __init__(self, a,b):
        self.qty = a
        self.price = b
        print("Total = ", (self.qty * self.price))

    def __del__ (self):
        print("Destructor called.")
            

p1 = product(3,5000)
p2 = product(5,15000)
p3 = product(3,4000)
p4 = product(2,1000)
p5 = product(4,5000)

