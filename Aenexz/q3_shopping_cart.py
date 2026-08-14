def add_item_bug(item, cart=[]):
    cart.append(item)
    return cart
print("PART A - Mutable Default Argument Bug")
print(add_item_bug("apple"))
print(add_item_bug("banana"))
user_cart = input("Enter an item for a separate cart: ")
print(add_item_bug(user_cart, cart=["bread"]))
print(add_item_bug("eggs"))
def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart
print("\nPART B - Correct Version")
item1 = input("Enter first item: ")
item2 = input("Enter second item: ")
print(add_item(item1))
print(add_item(item2))
def create_cart(owner, discount=0):
    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }
def add_to_cart(cart, name, price, qty=1):
    item = {
        "name": name,
        "price": price,
        "qty": qty
    }
    cart["items"].append(item)
def update_price(price_tuple, new_price):
    price_tuple[1] = new_price
def calculate_total(cart):
    total = 0
    for item in cart["items"]:
        total = total + (item["price"] * item["qty"])
    discount_amount = total * cart["discount"] / 100
    final_total = total - discount_amount
    return final_total
print("\nPART C - Shopping Cart")
owner1 = input("\nEnter Customer 1 name: ")
discount1 = float(input("Enter discount percentage: "))
cart1 = create_cart(owner1, discount1)
n1 = int(input("How many items for Customer 1? "))
for i in range(n1):
    print("\nItem", i + 1)
    name = input("Enter item name: ")
    price = float(input("Enter item price: "))
    qty = int(input("Enter quantity: "))
    add_to_cart(cart1, name, price, qty)
owner2 = input("\nEnter Customer 2 name: ")
discount2 = float(input("Enter discount percentage: "))
cart2 = create_cart(owner2, discount2)
n2 = int(input("How many items for Customer 2? "))
for i in range(n2):
    print("\nItem", i + 1)
    name = input("Enter item name: ")
    price = float(input("Enter item price: "))
    qty = int(input("Enter quantity: "))
    add_to_cart(cart2, name, price, qty)
print("\n===== CUSTOMER 1 CART =====")
print("Owner:", cart1["owner"])
print("Items:", cart1["items"])
print("Discount:", cart1["discount"], "%")
print("Final Total:", calculate_total(cart1))
print("\n===== CUSTOMER 2 CART =====")
print("Owner:", cart2["owner"])
print("Items:", cart2["items"])
print("Discount:", cart2["discount"], "%")
print("Final Total:", calculate_total(cart2))
print("\n===== TUPLE TEST =====")
price_tuple = ("Laptop", 50000)
print("Original tuple:", price_tuple)
try:
    new_price = float(input("Enter new price: "))
    update_price(price_tuple, new_price)
except TypeError:
    print("TypeError: Tuple elements cannot be modified.")
