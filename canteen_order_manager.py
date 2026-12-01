orders = []

for i in range(1,6):
    food = input(f"Enter Order {i}: ").strip()
    orders.append(food)

print(f"Original Orders: {orders}")
print()
additional = input(f"Enter Additional Order: ")
orders.append(additional)
print(f"Updated Orders: {orders}")
print()
priority = input(f"Enter Priority Order: ")
orders.insert(0,priority)
print(f"Updated Orders: {orders}")
print()
search = input("Search for an order: ").strip()

if search in orders:
    print(f"Number of occurrences: {orders.count(search)}")
    print(f"First Index: {orders.index(search)}")
    orders.remove(search)

else:
    print(f"Order not found.")

print()
cancel = input(f"Enter Order to Cancel: ")
orders.pop(orders.index(cancel))
print(f"Updated Orders: {orders}")
print(f"Last Order Removes: {cancel}")

print()
print("===== FINAL ORDER REPORT =====")
orders.sort()
print(f"Orders: {orders}")
print(f"Total Remaining: {len(orders)}")
