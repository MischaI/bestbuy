import products


class Store:
    def __init__(self, product_list):
        self.product_list = product_list

    def add_product(self, product):
        self.product_list.append(product)

    def remove_product(self, product):
        self.product_list.remove(product)

    def get_total_quantity(self):
        return sum(product.quantity for product in self.product_list)

    def get_all_products(self):
        return self.product_list

    def order(self, shopping_list):
        total_price = 0.0
        for product, quantity in shopping_list:
            total_price += product.buy(quantity)
        return total_price


def main():
    product_list = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250),
    ]

    best_buy = Store(product_list)
    available_products = best_buy.get_all_products()
    print(best_buy.get_total_quantity())
    print(best_buy.order([(available_products[0], 1), (available_products[1], 2)]))


if __name__ == "__main__":
    main()
