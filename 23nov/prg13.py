class area:
    def seta(self):
        self.a = 3.5
        return(self.a)

    def setb(self):
            self.b = 4.5
            return(self.b)
    
class circle(area):
    def display(self):
        self.r = area.seta(self)
        self.x = 3.14*self.r*self.r
        print("Area of circle: ", self.x)

class rectangle(area):
     def demo(self):
          self.l = area.seta(self)
          self.b = area.setb(self)
          print("Area of rectangle: ", self.l*self.b)

c1 = circle()
c1.display()

r1 = rectangle()
r1.demo()