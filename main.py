import products
import store


def start(store_object):
    while True:
        print("\nStore Menu")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        choice = input("Please choose a number: ")

        if choice == "1":
            print("------")
            active_prods = best_buy.get_all_products()
            for i, p in enumerate(active_prods, 1):
                print(f"{i}. {p.show()}")
            print("------")
        elif choice == "2":
            print(f"Total quantity in store: {store_object.get_total_quantity()}")

        elif choice == "3":
            products_list = store_object.get_all_products()
            shopping_list = []

            print("\nAvailable products:")
            for i, product in enumerate(products_list, start=1):
                print(f"{i}. {product.show()}")

            while True:
                product_choice = input("Enter product number (or 'done' to finish): ")

                if product_choice.lower() == "done":
                    break

                try:
                    product_index = int(product_choice) - 1
                    if product_index < 0 or product_index >= len(products_list):
                        print(f"Invalid product number. Please enter a number between 1 and {len(products_list)}.")
                        continue
                except ValueError:
                    print("Invalid input. Please enter a valid product number or 'done'.")
                    continue

                try:
                    quantity = int(input("Enter quantity: "))
                    if quantity <= 0:
                        print("Quantity must be a positive number. Please try again.")
                        continue
                except ValueError:
                    print("Invalid input. Please enter a valid quantity.")
                    continue

                shopping_list.append((products_list[product_index], quantity))

            if shopping_list:
                try:
                    total = store_object.order(shopping_list)
                    print(f"Order successful! Total cost: {total}")
                except Exception as e:
                    print("Order failed:", e)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    # setup initial stock of inventory
    product_list = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250),
    ]

    best_buy = store.Store(product_list)
    start(best_buy)
