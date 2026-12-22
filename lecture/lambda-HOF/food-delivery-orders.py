from functools import reduce

orders = [
 {'id': 'O101', 'amount': 450, 'status': 'Delivered'},
 {'id': 'O102', 'amount': 250, 'status': 'Pending'},
 {'id': 'O103', 'amount': 600, 'status': 'Delivered'},
 {'id': 'O104', 'amount': 300, 'status': 'Cancelled'},
]


# return full record of delivered orders
delivered_orders = list(filter(lambda x: x['status'] == 'Delivered', orders))
print(f"delivered orders: {delivered_orders} \n")

# calculate 5% service charge on each order amount
order_amount_with_service_charge = list(map(lambda x: x['amount'] * 1.05, orders))
print(f"order amount with 5% service charge: {order_amount_with_service_charge} \n")

# revenue from delivered orders
revenue_from_delivered_orders = reduce(lambda total, x: total + x['amount'], filter(lambda x: x['status'] == 'Delivered', orders), 0)
print(f"revenue from delivered orders: {revenue_from_delivered_orders} \n")


# sort with amount in decreasing order
sorted_with_amount = sorted(orders, key=lambda x: x['amount'], reverse=True)
print(f"orders with amount by decreasing order: {sorted_with_amount} \n")


# order IDs which are not cancelled
orders_not_cancelled = list(map(lambda x: x['id'], filter(lambda x: x['status'] != 'Cancelled', orders)))
print(f"orders which are not cancelled: {orders_not_cancelled} \n")
