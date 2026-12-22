drivers = [
 {'name': 'Amit', 'km': 3, 'rating': 4.8, 'available': True},
 {'name': 'Sara', 'km': 1, 'rating': 4.5, 'available': False},
 {'name': 'Neha', 'km': 2, 'rating': 4.7, 'available': True},
 {'name': 'Vijay', 'km': 6, 'rating': 4.9, 'available': True},
]

# records of available drivers within 5 km
drivers_within_5km = list(filter(lambda x: x['km'] < 5 and x['available'] == True, drivers))
print(f"drivers within 5 km range: {drivers_within_5km}\n")

# sorted records by distance, nearest first
sorted_by_distance = sorted(drivers, key=lambda x: x['km'])
print(f"sorted drivers by distance: {sorted_by_distance}\n")

# highest rating driver
highest_rating_driver = max(drivers, key=lambda x: x['rating'])
print(f"highest rating driver: {highest_rating_driver}\n")

# find nearest available driver
nearest_available_driver = min(filter(lambda x: x['available'] == True, drivers), key=lambda x: x['km'])
print(f"nearest available driver: {nearest_available_driver} \n")

# select available drivers within 5 km, sort by distance ascending and return names
available_drivers = list(map(
	lambda x: x['name'],
	sorted(filter(lambda x: x['km'] < 5 and x['available'] == True, drivers), key=lambda x: x['km'])
))
print(f"sorted available drivers within 5 km: {available_drivers} \n")
