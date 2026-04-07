# Store all products
products = {}

# Store carts (user → products)
carts = {}

# Track reserved stock
reservations = {}

# Product class
class Product:
    def __init__(self, pid, name, price, stock):
        self.pid = pid
        self.name = name
        self.price = price
        self.stock = stock


# ---------------- PRODUCT FUNCTIONS ----------------

def add_product():
    pid = input("Enter Product ID: ")

    if pid in products:
        print("❌ Product already exists")
        return

    name = input("Enter Product Name: ")
    price = int(input("Enter Price: "))
    stock = int(input("Enter Stock: "))

    if stock < 0:
        print("❌ Stock cannot be negative")
        return

    products[pid] = Product(pid, name, price, stock)
    print("✅ Product added successfully")


def view_products():
    if not products:
        print("No products available")
        return

    print("\n--- Product List ---")
    for p in products.values():
        print(f"ID: {p.pid}, Name: {p.name}, Price: {p.price}, Stock: {p.stock}")


# ---------------- RESERVATION SYSTEM ----------------

def reserve_stock(pid, qty):
    product = products[pid]
    available = product.stock - reservations.get(pid, 0)

    if available < qty:
        return False

    reservations[pid] = reservations.get(pid, 0) + qty
    return True


def release_stock(pid, qty):
    if pid in reservations:
        reservations[pid] -= qty


# ---------------- CART FUNCTIONS ----------------

def add_to_cart():
    user = input("Enter User Name: ")
    pid = input("Enter Product ID: ")
    qty = int(input("Enter Quantity: "))

    if pid not in products:
        print("❌ Product not found")
        return

    # ✅ NEW: Reservation check
    if not reserve_stock(pid, qty):
        print("❌ Stock not available (already reserved)")
        return

    carts.setdefault(user, {})
    carts[user][pid] = carts[user].get(pid, 0) + qty

    print("✅ Added to cart")


def view_cart():
    user = input("Enter User Name: ")

    if user not in carts or not carts[user]:
        print("🛒 Cart is empty")
        return

    print(f"\n--- {user}'s Cart ---")
    for pid, qty in carts[user].items():
        product = products[pid]
        print(f"{product.name} (ID: {pid}) - Qty: {qty}")


# ---------------- MENU (ALWAYS LAST) ----------------

while True:
    print("\n1. Add Product")
    print("2. View Products")
    print("3. Add to Cart")
    print("4. View Cart")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        view_products()
    elif choice == "3":
        add_to_cart()
    elif choice == "4":
        view_cart()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice")