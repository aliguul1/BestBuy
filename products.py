class Product:
    def __init__(self, name, price, quantity):
        # Validation checks
        if not name:
            raise ValueError("Product name cannot be empty.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)
        self.active = True

    def get_quantity(self):
        return self.quantity

    def set_quantity(self, quantity):
        self.quantity = quantity
        # Automatic deactivation if stock hits zero
        if self.quantity <= 0:
            self.deactivate()

    def is_active(self):
        return self.active

    def activate(self):
        self.active = True

    def deactivate(self):
        self.active = False

    def show(self):
        return f"{self.name}, Price: {self.price}, Quantity: {self.quantity}"

    def buy(self, quantity):
        if quantity <= 0:
            raise ValueError("Amount to buy must be greater than zero.")
        if quantity > self.quantity:
            raise ValueError("Not enough stock available!")

        total_price = self.price * quantity
        self.quantity -= quantity

        # Check if we should deactivate after purchase
        if self.quantity == 0:
            self.deactivate()

        return float(total_price)


# bose = Product("Bose QuietComfort Earbuds", price=250, quantity=500)
# mac = Product("MacBook Air M2", price=1450, quantity=100)
#
# print(bose.buy(50), "Bose QuietComfort Earbuds")
# print(mac.buy(100), "MacBook Air M2")
# print(mac.is_active())
#
# bose.show()
# mac.show()
#
# bose.set_quantity(1000)
# bose.show()
