from functools import reduce

products = [
	{'name': 'Cement', 'stock': 8, 'price': 350},
	{'name': 'Paint', 'stock': 20, 'price': 500},
	{'name': 'Tiles', 'stock': 0, 'price': 60},
	{'name': 'Pipe', 'stock': 12, 'price': 100}
]

# products with stocks less than 10
stocks_less_than_10 = list(filter(lambda s: s['stock'] < 10, products))
print(f"stocks less than 10: {stocks_less_than_10}\n")

# list with name and value, where value is stock * price
products_with_value = list(map(lambda x: {'name': x['name'], 'value': x['price'] * x['stock']}, products))
print(f"products with value: {products_with_value}\n")

# combined value of all inventory
total_inventory = reduce(lambda total, x: total + x['stock'] * x['price'], products, 0)
print(f"Combined value of inventory: {total_inventory} \n")

# sort products by stock quantity, highest first
sort_by_stock = sorted(products, key=lambda x: x['stock'], reverse=True)
print(f"sort products by stock quantity: {sort_by_stock}\n")

# products that are available in stocks
products_available = list(map(lambda x: x['name'], filter(lambda x: x['stock'] > 0, products)))
print(f"products available in stock: {products_available}\n")
