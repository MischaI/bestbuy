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