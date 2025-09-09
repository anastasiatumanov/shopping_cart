class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ${self.price:.2f}"

class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_product(self, product: Product, quantity=1):
        for item in self.items:
            if item.product == product:
                item.quantity += quantity
                return
        self.items.append(CartItem(product, quantity))
    
    def remove_product(self, product: Product):
        if product in self.items:
            self.items.remove(product)
    
    def calculate_total(self):
        subtotal = sum(item.total_price() for item in self.items)
        tax = subtotal * tax_rate
        total = subtotal + tax - discount
        return max(total, 0)

    def show_cart(self):
        if not self.items:
            return "Your cart is empty."
        return "\n".join(str(item) for item in self.items)

class CartItem:
    def __init__(self, product: Product, quantity: int):
        self.product = product
        self.quantity = quantity

    def total_price(self):
        return self.product.price * self.quantity
    
    def __str__(self):
        return f"{self.product.name} x {self.quantity} - ${self.total_price():.2f}"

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