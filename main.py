# ---------------------------------------------------------------------
# RESTAURANT MANAGEMENT SYSTEM
# Class 12 Project – File Handling Only (menu.txt + orders.txt)
# ---------------------------------------------------------------------

import os

MENU_FILE = "menu.txt"
ORDERS_FILE = "orders.txt"

# Ensure files exist
def ensure_files():
    if not os.path.exists(MENU_FILE):
        open(MENU_FILE, "w").close()
    if not os.path.exists(ORDERS_FILE):
        open(ORDERS_FILE, "w").close()

# -----------------------------------------------------------
# MENU FUNCTIONS (Add / Update / View / Remove)
# -----------------------------------------------------------

def read_menu():
    menu = {}
    with open(MENU_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            parts = line.split("|")
            mid = parts[0]
            name = parts[1]
            price = float(parts[2])
            desc = parts[3] if len(parts) > 3 else ""
            menu[mid] = {"name": name, "price": price, "desc": desc}
    return menu

def write_menu(menu):
    with open(MENU_FILE, "w") as f:
        for mid, item in menu.items():
            f.write(mid + "|" + item["name"] + "|" + str(item["price"]) + "|" + item["desc"] + "\n")

def next_id(ids):
    if len(ids) == 0:
        return "1"
    nums = [int(i) for i in ids]
    return str(max(nums) + 1)

def add_menu_item():
    menu = read_menu()
    mid = next_id(menu.keys())
    name = input("Enter item name: ")
    price = input("Enter price: ")
    desc = input("Enter description: ")

    try:
        price = float(price)
    except:
        print("Invalid price!")
        return
    
    menu[mid] = {"name": name, "price": price, "desc": desc}
    write_menu(menu)
    print("Item added successfully.")

def update_menu_item():
    menu = read_menu()
    mid = input("Enter item ID to update: ")
    if mid not in menu:
        print("Item not found!")
        return

    print("Leave field blank to keep old value.")
    name = input(f"Name ({menu[mid]['name']}): ") or menu[mid]["name"]
    p = input(f"Price ({menu[mid]['price']}): ")
    desc = input(f"Description ({menu[mid]['desc']}): ") or menu[mid]["desc"]

    if p.strip() == "":
        price = menu[mid]["price"]
    else:
        try:
            price = float(p)
        except:
            print("Invalid price!")
            return

    menu[mid] = {"name": name, "price": price, "desc": desc}
    write_menu(menu)
    print("Item updated.")

def remove_menu_item():
    menu = read_menu()
    mid = input("Enter item ID to remove: ")
    if mid in menu:
        del menu[mid]
        write_menu(menu)
        print("Item removed.")
    else:
        print("Item not found.")

def view_menu():
    menu = read_menu()
    print("\nID | Name | Price | Description")
    print("------------------------------------------")
    for mid, item in menu.items():
        print(mid, "|", item["name"], "|", item["price"], "|", item["desc"])
    print()

# -----------------------------------------------------------
# ORDERING FUNCTIONS (View / Place / Change Status / Delete)
# -----------------------------------------------------------

def read_orders():
    orders = {}
    with open(ORDERS_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            oid, items, total, status = line.split("|")
            orders[oid] = {
                "items": items,
                "total": float(total),
                "status": status
            }
    return orders

def write_orders(orders):
    with open(ORDERS_FILE, "w") as f:
        for oid, o in orders.items():
            f.write(oid + "|" + o["items"] + "|" + str(o["total"]) + "|" + o["status"] + "\n")

def place_order():
    menu = read_menu()
    view_menu()
    print("Enter items like: 1:2, 3:1")
    raw = input("Enter order: ")

    try:
        entries = [x.strip() for x in raw.split(",")]
    except:
        print("Invalid format.")
        return

    total = 0
    order_items = []

    for e in entries:
        if ":" not in e:
            print("Invalid format.")
            return
        mid, qty = e.split(":")
        mid = mid.strip()
        qty = qty.strip()
        if mid not in menu:
            print("Invalid item ID:", mid)
            return
        qty = int(qty)
        total += menu[mid]["price"] * qty
        order_items.append(f"{mid}:{qty}")

    orders = read_orders()
    oid = next_id(orders.keys())

    with open(ORDERS_FILE, "a") as f:
        f.write(oid + "|" + ",".join(order_items) + "|" + str(total) + "|placed\n")

    print("Order placed successfully. Order ID:", oid)

def view_orders():
    orders = read_orders()
    print("\nID | Items | Total | Status")
    print("--------------------------------------")
    for oid, o in orders.items():
        print(oid, "|", o["items"], "|", o["total"], "|", o["status"])
    print()

def change_order_status():
    orders = read_orders()
    oid = input("Enter Order ID: ")
    if oid not in orders:
        print("Order not found.")
        return
    new = input("Enter new status: ")
    orders[oid]["status"] = new
    write_orders(orders)
    print("Status updated.")

def delete_order():
    orders = read_orders()
    oid = input("Enter Order ID to delete: ")
    if oid in orders:
        del orders[oid]
        write_orders(orders)
        print("Order deleted.")
    else:
        print("Order not found.")

# -----------------------------------------------------------
# MAIN MENUS
# -----------------------------------------------------------

def staff_menu():
    while True:
        print("\n--- STAFF MENU ---")
        print("1. View Menu")
        print("2. Add Item")
        print("3. Update Item")
        print("4. Remove Item")
        print("5. Back")
        ch = input("Choice: ")

        if ch == "1": view_menu()
        elif ch == "2": add_menu_item()
        elif ch == "3": update_menu_item()
        elif ch == "4": remove_menu_item()
        elif ch == "5": break
        else: print("Invalid choice.")

def user_menu():
    while True:
        print("\n--- USER MENU ---")
        print("1. View Menu")
        print("2. Place Order")
        print("3. Back")
        ch = input("Choice: ")

        if ch == "1": view_menu()
        elif ch == "2": place_order()
        elif ch == "3": break
        else: print("Invalid choice.")

def order_management_menu():
    while True:
        print("\n--- ORDER MANAGEMENT ---")
        print("1. View Orders")
        print("2. Change Order Status")
        print("3. Delete Order")
        print("4. Back")
        ch = input("Choice: ")

        if ch == "1": view_orders()
        elif ch == "2": change_order_status()
        elif ch == "3": delete_order()
        elif ch == "4": break
        else: print("Invalid choice.")

# -----------------------------------------------------------
# MAIN FUNCTION
# -----------------------------------------------------------

def main():
    ensure_files()
    while True:
        print("\n=== RESTAURANT MANAGEMENT SYSTEM ===")
        print("1. Staff")
        print("2. User")
        print("3. Order Management")
        print("4. Exit")
        ch = input("Choice: ")

        if ch == "1": staff_menu()
        elif ch == "2": user_menu()
        elif ch == "3": order_management_menu()
        elif ch == "4":
            print("Thank you!")
            break
        else:
            print("Invalid choice.")

main()
