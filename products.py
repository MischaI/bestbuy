from operator import concat

class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.active = False

    def get_quantity(self):
        return self.quantity
    def get_price(self):
        return self.price
    def get_active(self):
        return self.active
    def get_name(self):
        return self.name

    def set_quantity(self, quantity):
        self.quantity = quantity
    def set_price(self, price):
        self.price = price
    def set_active(self, active):
        self.active = active
    def set_name(self, name):
        self.name = name

    def activate(self):
        self.active = True

    def deactivate(self):
        self.active = False

    def show(self):
        print(f"{self.name}, {self.price}, {self.quantity}")

    def buy(self, quantity):
        self.quantity -= quantity
        return float(quantity * self.price)

    def is_active(self):
        return self.get_active()




bose = Product("Bose QuietComfort Earbuds", price=250, quantity=500)
mac = Product("MacBook Air M2", price=1450, quantity=100)

print (bose.get_quantity())
print (mac.get_quantity())

print(bose.buy(50))
print(mac.buy(100))
print(mac.is_active())

bose.show()
mac.show()

bose.set_quantity(1000)
bose.show()