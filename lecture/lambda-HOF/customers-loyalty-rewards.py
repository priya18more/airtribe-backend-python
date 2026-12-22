from functools import reduce
customers = [
 {'name': 'Diya', 'spent': 12000, 'orders': 8},
 {'name': 'Raj', 'spent': 4500, 'orders': 3},
 {'name': 'Ali', 'spent': 15000, 'orders': 10},
 {'name': 'Isha', 'spent': 8000, 'orders': 5},
]

# Create a lambda that accepts one customer dictionary and returns its spent amount divided by orders. Test it on Diya
avg_spend_per_order = lambda customer: customer['spent'] / customer['orders']
print(f"avg spend per order: {avg_spend_per_order(customers[0])} \n")

# records with spending of at least 8000 and at least 5 orders
customers_with_8k_5ord = list(filter(lambda x: x['spent'] >= 8000 and x['orders'] >= 5, customers))
print(f"cutomers with 8k and 5 orders: {customers_with_8k_5ord} \n")

# list with name and points. one point for every 100 spent
cutomers_with_points = list(map(lambda x: {'name': x['name'], 'point' : x['spent'] // 100}, customers))
print(f"customers with points: {cutomers_with_points} \n")

# total spending of all customers
total_spending = reduce(lambda total, x: total + x['spent'], customers, 0)
print(f"total spending of customers: {total_spending} \n")

# customers with at least 8k, rank by spending, highest first and their names
customers_with_8k = list(map(
	lambda x: x['name'], 
	sorted(filter(lambda x: x['spent'] >= 8000, customers), key=lambda x: x['spent'], reverse=True)
))
print(f"customers with at least 8k, rank by spending, highest first and their names: {customers_with_8k} \n")