import products
import store


def start(store_obj):
    while True:
        print("\n1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        choice = input("Please choose an option (1-4): ").strip()

        if choice == "1":
            for number, product in enumerate(store_obj.get_all_products(), start=1):
                print(
                    f"{number}. {product.get_name()} - "
                    f"${product.get_price():.2f}, quantity: {product.get_quantity()}"
                )
        elif choice == "2":
            print(f"Total quantity in store: {store_obj.get_total_quantity()}")
        elif choice == "3":
            available_products = store_obj.get_all_products()
            shopping_list = []

            while True:
                for number, product in enumerate(available_products, start=1):
                    already_ordered = sum(
                        quantity for ordered_product, quantity in shopping_list
                        if ordered_product is product
                    )
                    remaining = product.get_quantity() - already_ordered
                    print(f"{number}. {product.get_name()} ({remaining} available)")

                selection = input("Product number (press Enter to finish): ").strip()
                if not selection:
                    break

                try:
                    product_number = int(selection)
                    if not 1 <= product_number <= len(available_products):
                        raise ValueError
                except ValueError:
                    print("Please enter a valid product number.")
                    continue

                product = available_products[product_number - 1]
                already_ordered = sum(
                    quantity for ordered_product, quantity in shopping_list
                    if ordered_product is product
                )
                remaining = product.get_quantity() - already_ordered

                try:
                    quantity = int(input("Quantity: "))
                    if not 1 <= quantity <= remaining:
                        print(f"Enter a quantity from 1 to {remaining}.")
                        continue
                except ValueError:
                    print("Please enter a whole number.")
                    continue

                shopping_list.append((product, quantity))

            if shopping_list:
                total_price = store_obj.order(shopping_list)
                print(f"Order placed. Total price: ${total_price:.2f}")
            else:
                print("No products were ordered.")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")


# Set up the initial inventory.
product_list = [
    products.Product("MacBook Air M2", price=1450, quantity=100),
    products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
    products.Product("Google Pixel 7", price=500, quantity=250),
]
best_buy = store.Store(product_list)


if __name__ == "__main__":
    start(best_buy)
