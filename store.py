import products


class Store:
    def __init__(self, product_list):
        """Initializes the store with a list of products."""
        self.products = product_list

    def add_product(self, product):
        """Adds a new product to the store's inventory."""
        self.products.append(product)

    def remove_product(self, product):
        """Removes a product from the store's inventory."""
        if product in self.products:
            self.products.remove(product)

    def get_total_quantity(self) -> int:
        """Returns the sum of quantities of all products in the store."""
        total = sum(product.get_quantity() for product in self.products)
        return total

    def get_all_products(self):
        """Returns a list of all products that are currently active."""
        return [product for product in self.products if product.is_active()]

    def order(self, shopping_list) -> float:
        """
        Receives a list of tuples (Product, quantity).
        Processes the purchase and returns the total cost.
        """
        total_payment = 0.0
        for product, quantity in shopping_list:
            # We call the 'buy' method from the Product class
            # This handles internal quantity updates and validation
            try:
                total_payment += product.buy(quantity)
            except Exception as e:
                print(f"Error processing order for {product.name}: {e}")
                # You could choose to re-raise or continue depending on requirements
        return total_payment


# # --- Testing Logic ---
# if __name__ == "__main__":
#     product_list = [
#         products.Product("MacBook Air M2", price=1450, quantity=100),
#         products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
#         products.Product("Google Pixel 7", price=500, quantity=250),
#     ]
#
#     best_buy = Store(product_list)
#     active_products = best_buy.get_all_products()
#
#     print(f"Total items in store: {best_buy.get_total_quantity()}")
#     # Ordering 1 MacBook and 2 Bose Earbuds
#     order_cost = best_buy.order([(active_products[0], 1), (active_products[1], 2)])
#     print(f"Order cost: {order_cost} dollars.")