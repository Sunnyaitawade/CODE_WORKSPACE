class Car :
    def __init__(self,brand,model,color,price):
        self.brand = brand
        self.model = model
        self.color = color
        self.price = price

    def display(self):
        print(self.brand,self.model,self.color,self.price)

def displayAll(*kargs):
    for k in kargs:
        k.display()


