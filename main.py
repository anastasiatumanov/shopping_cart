class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ${self.price:.2f}"

class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_product(self, product: Product):
        self.items.append(product)
    
    def remove_product(self, product: Product):
        if product in self.items:
            self.items.remove(product)
    
    def calculate_total(self):
        return sum(item.price for item in self.items)

    def show_cart(self):
        if not self.items:
            return "Your cart is empty."
        return "\n".join(str(item) for item in self.items)

class Customer:
    def __init__(self, name):
        self.name = name
        self.cart = ShoppingCart()
    
    def checkout(self):
        total = self.cart.calculate_total()
        print(f"Total amount for {self.name} is: ${total:.2f}")

apple = Product("Apple", 0.99)
shoes = Product("Shoes", 49.99)

alice = Customer("Alice")
alice.cart.add_product(apple)
alice.cart.add_product(shoes)

print("Cart:")
alice.cart.show_cart()
alice.checkout()