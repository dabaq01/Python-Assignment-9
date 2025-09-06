"""
TASK: Create a ShoppingCart class.

Requirements:
1. Store cart items in a dictionary (item → quantity).
2. Provide a method to add items.
3. Provide a method to remove items.
4. Provide a method to clear the cart.
5. Provide a method to calculate total price (with price list).

Example Usage:
    prices = {"Shirt": 5000, "Shoes": 12000}
    cart = ShoppingCart(prices)
    cart.add_item("Shirt", 2)
    print(cart.calculate_total())  # 10000
    cart.remove_item("Shirt", 1)
    print(cart.calculate_total())  # 5000
"""
#Create a ShoppingCart class
class ShoppingCart:
    def __init__(self, price_list):
#Store cart items in a dictionary {item: quantity}
        self.cart = {}
        self.price_list = price_list

    def add_item(self, item, quantity=1):
#Provide a method to add items
        if item not in self.price_list:
            return f"{item} not in price list."
        self.cart[item] = self.cart.get(item, 0) + quantity
        return f"Added {quantity} {item}(s)."

    def remove_item(self, item, quantity=1):
        if item not in self.cart:
#Provide a method to remove items
            return f"{item} not in cart."
        if quantity >= self.cart[item]:
            del self.cart[item]
            return f"Removed all {item}(s)."
        self.cart[item] -= quantity
        return f"Removed {quantity} {item}(s)."

    def clear_cart(self):
#Provide a method to clear the cart
        self.cart.clear()
        return "Cart cleared."

    def calculate_total(self):
#Provide a method to calculate total price (with price list)
        total = 0
        for item, qty in self.cart.items():
            total += self.price_list.get(item, 0) * qty
        return total

prices = {"Shirt": 5000, "Shoes": 12000}
cart = ShoppingCart(prices)
cart.add_item("Shirt", 2)
print(cart.calculate_total())  # 10000
cart.remove_item("Shirt", 1)
print(cart.calculate_total())  # 5000
