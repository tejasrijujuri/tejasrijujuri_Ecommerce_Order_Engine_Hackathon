import threading
import time
import random
from collections import defaultdict

# ---------------- GLOBALS ----------------
products = {}
carts = defaultdict(dict)
orders = {}
logs = []
locks = defaultdict(threading.Lock)
failure_mode = False
order_counter = 1
user_orders_time = defaultdict(list)

# ---------------- LOGGER ----------------
def log(msg):
    logs.append(f"[{time.strftime('%H:%M:%S')}] {msg}")

# ---------------- PRODUCT SERVICE ----------------
def add_product():
    pid = input("Product ID: ")

    if pid in products:
        print("Duplicate ID!")
        return

    name = input("Name: ")
    price = float(input("Price: "))
    stock = int(input("Stock: "))

    if stock < 0:
        print("Stock cannot be negative")
        return

    products[pid] = {
        "name": name,
        "price": price,
        "stock": stock
    }

    log(f"Product {pid} added")

def view_products():
    print("\n--- PRODUCT LIST ---")
    if not products:
        print("No products available")
        return

    for pid, p in products.items():
        print(f"ID: {pid}")
        print(f"Name: {p['name']}")
        print(f"Price: ₹{p['price']}")
        print(f"Stock: {p['stock']}")
        print("----------------------")

def low_stock():
    print("\n--- LOW STOCK PRODUCTS ---")
    found = False
    for pid, p in products.items():
        if p["stock"] < 5:
            print(pid, p)
            found = True
    if not found:
        print("No low stock items")

# ---------------- CART SERVICE ----------------
def add_to_cart(user):
    pid = input("Product ID: ")
    qty = int(input("Qty: "))

    if pid not in products:
        print("Invalid product")
        return

    with locks[pid]:
        if products[pid]["stock"] < qty:
            print("Not enough stock")
            return

        products[pid]["stock"] -= qty  # reserve
        carts[user][pid] = carts[user].get(pid, 0) + qty

    log(f"{user} added {pid} x{qty}")

def remove_from_cart(user):
    pid = input("Product ID: ")

    if pid not in carts[user]:
        print("Item not in cart")
        return

    qty = carts[user][pid]

    with locks[pid]:
        products[pid]["stock"] += qty  # release

    del carts[user][pid]
    print("Removed from cart")

def view_cart(user):
    print("\n--- YOUR CART ---")
    cart = carts[user]

    if not cart:
        print("Cart is empty")
        return

    for pid, qty in cart.items():
        print(f"{products[pid]['name']} (ID:{pid}) → Qty: {qty}")

# ---------------- COUPON ----------------
def apply_coupon(total, cart):
    if total > 1000:
        total *= 0.9

    for pid, qty in cart.items():
        if qty > 3:
            total *= 0.95

    return total

# ---------------- PAYMENT ----------------
def payment():
    if failure_mode:
        return False
    return random.choice([True, True, False])

# ---------------- ORDER ENGINE ----------------
def place_order(user):
    global order_counter

    cart = carts[user]
    if not cart:
        print("Cart is empty")
        return

    # Fraud detection (3 orders/min)
    now = time.time()
    user_orders_time[user] = [t for t in user_orders_time[user] if now - t < 60]

    if len(user_orders_time[user]) >= 3:
        print("Fraud detected 🚫")
        return

    oid = f"O{order_counter}"
    order_counter += 1

    total = sum(products[p]["price"] * q for p, q in cart.items())
    total = apply_coupon(total, cart)

    orders[oid] = {
        "user": user,
        "items": cart.copy(),
        "total": total,
        "state": "CREATED"
    }

    log(f"{oid} CREATED")

    # Payment step
    orders[oid]["state"] = "PENDING_PAYMENT"

    print("Processing payment...")

    if not payment():
        rollback_order(oid)
        print("Payment failed ❌")
        return

    orders[oid]["state"] = "PAID"
    orders[oid]["state"] = "SHIPPED"
    orders[oid]["state"] = "DELIVERED"

    carts[user] = {}
    user_orders_time[user].append(now)

    log(f"{oid} SUCCESS")
    print("Order placed successfully ✅:", oid)

# ---------------- ROLLBACK ----------------
def rollback_order(oid):
    order = orders[oid]

    for pid, qty in order["items"].items():
        with locks[pid]:
            products[pid]["stock"] += qty

    order["state"] = "FAILED"
    log(f"{oid} ROLLBACK")

# ---------------- CANCEL ----------------
def cancel_order():
    oid = input("Order ID: ")

    if oid not in orders:
        print("Invalid order")
        return

    if orders[oid]["state"] in ["CANCELLED", "DELIVERED"]:
        print("Cannot cancel this order")
        return

    for pid, qty in orders[oid]["items"].items():
        products[pid]["stock"] += qty

    orders[oid]["state"] = "CANCELLED"
    print("Order cancelled")

# ---------------- RETURN ----------------
def return_product():
    oid = input("Order ID: ")

    if oid not in orders:
        print("Invalid order")
        return

    for pid, qty in orders[oid]["items"].items():
        products[pid]["stock"] += qty

    orders[oid]["state"] = "RETURNED"
    print("Product returned")

# ---------------- VIEW ORDERS ----------------
def view_orders():
    print("\n--- ORDERS ---")
    if not orders:
        print("No orders yet")
        return

    for oid, o in orders.items():
        print(f"Order ID: {oid}")
        print(f"User: {o['user']}")
        print(f"Items: {o['items']}")
        print(f"Total: ₹{o['total']}")
        print(f"Status: {o['state']}")
        print("----------------------")

# ---------------- CONCURRENCY ----------------
def simulate_users():
    print("Simulating concurrent users...")

    t1 = threading.Thread(target=add_to_cart, args=("UserA",))
    t2 = threading.Thread(target=add_to_cart, args=("UserB",))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

# ---------------- FAILURE MODE ----------------
def trigger_failure():
    global failure_mode
    failure_mode = not failure_mode
    print("Failure mode:", failure_mode)

# ---------------- LOGS ----------------
def view_logs():
    print("\n--- LOGS ---")
    for l in logs:
        print(l)

# ---------------- MENU ----------------
def menu():
    user = "user1"

    while True:
        print("\n----- MENU -----")
        print("1. Add Product")
        print("2. View Products")
        print("3. Add to Cart")
        print("4. Remove from Cart")
        print("5. View Cart")
        print("6. Apply Coupon")
        print("7. Place Order")
        print("8. Cancel Order")
        print("9. View Orders")
        print("10. Low Stock Alert")
        print("11. Return Product")
        print("12. Simulate Concurrent Users")
        print("13. View Logs")
        print("14. Trigger Failure Mode")
        print("0. Exit")

        ch = input("Enter Choice: ")

        if ch == "1":
            add_product()
        elif ch == "2":
            view_products()
        elif ch == "3":
            add_to_cart(user)
        elif ch == "4":
            remove_from_cart(user)
        elif ch == "5":
            view_cart(user)
        elif ch == "6":
            print("Coupon applied automatically during order")
        elif ch == "7":
            place_order(user)
        elif ch == "8":
            cancel_order()
        elif ch == "9":
            view_orders()
        elif ch == "10":
            low_stock()
        elif ch == "11":
            return_product()
        elif ch == "12":
            simulate_users()
        elif ch == "13":
            view_logs()
        elif ch == "14":
            trigger_failure()
        elif ch == "0":
            print("Exiting...")
            break
        else:
            print("Invalid choice")

# ---------------- RUN ----------------
if __name__ == "__main__":
    menu()
