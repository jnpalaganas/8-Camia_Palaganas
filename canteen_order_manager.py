# Jaelle Elyse Palaganas
# 8-Camia
# November 24, 2026

orders = []

for i in range(1, 6):
    order = input(f"Enter Order {i}: ")
    orders.append(order)

print(f"\nOriginal Orders: \n{orders}")
add_order = input("Enter additional order: ")
orders.append(add_order)
print(f"Updated Orders: \n{orders}")
prio_order = input("Enter priority order: ")
orders.insert(0, prio_order)
print(f"Updated Orders: \n{orders}")

search_order = input("\nSearch for an order: ")
print(f"Number of Occurrences: {orders.count(search_order)}")
print(f"First Index: {orders.index(search_order)}")

cancel_order = input("\nEnter order to cancel: ")
orders.remove(cancel_order)
print(f"Updated Orders: \n{orders}")

cancel_order_2 = input(f"\nLast Order Removed: ")
orders.remove(cancel_order_2)

print("\n===== FINAL ORDER REPORT =====")
print(f"Orders: {orders}")
print(f"Total Remaining Orders: {len(orders)}")