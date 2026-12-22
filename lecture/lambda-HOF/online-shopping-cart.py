from functools import reduce

cart = [
    {'name': 'Rice', 'price': 60, 'qty': 3},
    {'name': 'Milk', 'price': 30, 'qty': 2},
    {'name': 'Oil', 'price': 150, 'qty': 1},
    {'name': 'Bread', 'price': 40, 'qty': 2}
]

# list of product names from cart
product_name = list(map(lambda x: x['name'], cart))
print(f"Product names: {product_name}\n")

# price of each item in cart
total_price = list(map(lambda x: x['price'] * x['qty'], cart))
print(f"Total price: {total_price}\n")

# record of items with quantity greater thn 1
items_quantity_gt_1 = list(filter(lambda x: x['qty'] > 1, cart))
print(f"Items with quantity greater than 1: {items_quantity_gt_1}\n")

items_quantity_gt_1_name = list(map(lambda x: x['name'], list(filter(lambda x: x['qty'] > 1, cart))))
print(f"Items with quantity greater than 1: {items_quantity_gt_1_name}\n")

# total cart amount using price multiplied  by quantity
total_cart_amount = reduce(lambda acc, item: acc + item['price'] * item['qty'], cart, 0)
print(f"Total cart amount: {total_cart_amount}\n")

# sort full cart records by item subtotal, highest first
sorted_cart = sorted(cart, key=lambda x: x['price'] * x['qty'], reverse=True)
print(f"Sorted cart: {sorted_cart}\n")