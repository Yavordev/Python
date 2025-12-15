from logic.product import Product
import logic.discounts
from models.cart import Cart


p1 = Product("Laptop", 3500, "Electronics")
p2 = Product("Piłka nożna", 150, "Sports")
p3 = Product("Jabłko", 2.5, "Food")
p4 = Product("Call of Duty", 300, "Games")
p5 = Product("Call of Duty", 300, "Games")

cart = Cart()
cart.add_product(p1)
cart.add_product(p2)
cart.add_product(p3)
cart.add_product(p4)
cart.add_product(p5)

print(len(cart))
print(p1 in cart)
print(str(cart.total_price))

cart.apply_discounts()
print(str(cart.total_price))
print(cart)

cart.sort_price_asc()
print(cart)

if p4 == p5:
    print("Produkt 4 jest taki sam jak produkt 5")
else:
    print("Produkt 4 nie jest taki sam jak produkt 5")

if p1 != p5:
    print("Produkt 1 nie jest taki sam jak produkt 5")
else:
    print("Produkt 1 jest taki sam jak produkt 5")

if p2 < p5:
    print("Produkt 2 jest tańszy niż produkt 5")
else:
    print("Produkt 2 nie jest tańszy niż produkt 5")

cart.display_category("Electronics")
cart.display_category("Games")

print(cart[2])
print(cart[0])