"""Main dashboard menu for Arcane Shelf Cards & Collectibles inventory system."""

from models import Product, Vendor
from file_manager import load_all_data, save_all_data, export_combined_backup
from inventory_manager import (
    add_product,
    add_vendor,
    create_purchase_order,
    deactivate_product,
    edit_product_field,
    edit_vendor_field,
    find_po_by_number,
    find_product_by_id,
    find_vendor_by_id,
    get_reorder_suggestions,
    receive_purchase_order,
    search_products_by_category,
    search_products_by_name,
    search_products_by_vendor,
    search_vendors_by_name,
    sort_products_by_name,
    sort_products_by_price,
    sort_products_by_quantity,
    sort_products_by_vendor,
    sort_purchase_orders_by_date,
    update_product_quantity
)
from reports import (
    full_inventory_report,
    low_stock_report,
    open_purchase_orders_report,
    received_purchase_orders_report,
    reorder_suggestion_report,
    total_inventory_value_report,
    transaction_log_report
)


# Gets a non-empty string from the user.
# Parameters: prompt string.
# Returns: validated string.
def get_required_text(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Input cannot be blank.")


# Gets an integer from the user.
# Parameters: prompt string, allow_negative boolean.
# Returns: validated integer.
def get_int(prompt, allow_negative=False):
    while True:
        try:
            value = int(input(prompt))

            if not allow_negative and value < 0:
                print("Number cannot be negative.")
            else:
                return value
        except ValueError:
            print("Please enter a whole number.")


# Gets a float from the user.
# Parameters: prompt string, allow_negative boolean.
# Returns: validated float.
def get_float(prompt, allow_negative=False):
    while True:
        try:
            value = float(input(prompt))

            if not allow_negative and value < 0:
                print("Number cannot be negative.")
            else:
                return value
        except ValueError:
            print("Please enter a valid number.")


# Pauses the program so the user can read output.
# Parameters: none.
# Returns: None.
def pause():
    input("\nPress Enter to continue...")


# Prints a list of products.
# Parameters: products list.
# Returns: None.
def print_products(products):
    if not products:
        print("No products found.")
        return

    for product in products:
        print(product.display_summary())


# Prints a list of vendors.
# Parameters: vendors list.
# Returns: None.
def print_vendors(vendors):
    if not vendors:
        print("No vendors found.")
        return

    for vendor in vendors:
        print(vendor.display_summary())


# Prints a list of purchase orders.
# Parameters: purchase_orders list.
# Returns: None.
def print_purchase_orders(purchase_orders):
    if not purchase_orders:
        print("No purchase orders found.")
        return

    for po in purchase_orders:
        print(po.display_summary())


# Displays the main dashboard menu.
# Parameters: none.
# Returns: None.
def display_main_menu():
    print("\n" + "=" * 60)
    print("ARCANE SHELF CARDS & COLLECTIBLES")
    print("Inventory and Purchase Order System")
    print("=" * 60)
    print("1. Product Management")
    print("2. Vendor Management")
    print("3. Purchase Orders")
    print("4. Reports")
    print("5. Save Data")
    print("6. Export Combined Backup")
    print("7. Exit")


# Displays the product management menu.
# Parameters: none.
# Returns: None.
def display_product_menu():
    print("\n--- Product Management ---")
    print("1. Add Product")
    print("2. View All Products")
    print("3. Search Products")
    print("4. Edit Product")
    print("5. Deactivate Product")
    print("6. Sort Products")
    print("7. Back to Main Menu")


# Displays the vendor management menu.
# Parameters: none.
# Returns: None.
def display_vendor_menu():
    print("\n--- Vendor Management ---")
    print("1. Add Vendor")
    print("2. View All Vendors")
    print("3. Search Vendors")
    print("4. Edit Vendor")
    print("5. Back to Main Menu")


# Displays the purchase order menu.
# Parameters: none.
# Returns: None.
def display_po_menu():
    print("\n--- Purchase Orders ---")
    print("1. Create Purchase Order")
    print("2. View Purchase Orders")
    print("3. Search Purchase Order by Number")
    print("4. Search Purchase Orders by Vendor")
    print("5. Receive Shipment")
    print("6. Sort Purchase Orders by Date")
    print("7. Back to Main Menu")


# Displays the reports menu.
# Parameters: none.
# Returns: None.
def display_reports_menu():
    print("\n--- Reports ---")
    print("1. Full Inventory Report")
    print("2. Low-Stock Report")
    print("3. Total Inventory Value Report")
    print("4. Open Purchase Orders Report")
    print("5. Received Purchase Orders Report")
    print("6. Transaction Log Report")
    print("7. Reorder Suggestion Report")
    print("8. Back to Main Menu")


# Handles adding a new product from user input.
# Parameters: products list, vendors list, transactions list.
# Returns: None.
def handle_add_product(products, vendors, transactions):
    print("\nAdd Product")

    product_id = get_required_text("Product ID: ")

    if find_product_by_id(products, product_id):
        print("A product with that ID already exists.")
        return

    name = get_required_text("Product Name: ")
    category = get_required_text("Category: ")
    quantity = get_int("Quantity in Stock: ")
    reorder_level = get_int("Reorder Level: ")
    reorder_quantity = get_int("Reorder Quantity: ")
    unit_price = get_float("Unit Price: $")

    print("\nAvailable Vendors:")
    print_vendors(vendors)
    vendor_id = get_required_text("Vendor ID: ")

    if find_vendor_by_id(vendors, vendor_id) is None:
        print("Vendor ID does not exist. Product was not added.")
        return

    rarity_or_type = get_required_text("Rarity or Type: ")

    product = Product(
        product_id,
        name,
        category,
        quantity,
        reorder_level,
        reorder_quantity,
        unit_price,
        vendor_id,
        True,
        rarity_or_type
    )

    if add_product(products, transactions, product):
        print("Product added successfully.")
    else:
        print("Product could not be added.")


# Handles searching for products.
# Parameters: products list.
# Returns: None.
def handle_search_products(products):
    print("\nSearch Products")
    print("1. Search by Product ID")
    print("2. Search by Product Name")
    print("3. Search by Category")
    print("4. Search by Vendor ID")

    choice = input("Choose search type: ")

    if choice == "1":
        product_id = get_required_text("Product ID: ")
        product = find_product_by_id(products, product_id)

        if product:
            print(product.display_summary())
        else:
            print("Product not found.")
    elif choice == "2":
        search_term = get_required_text("Product Name Search: ")
        print_products(search_products_by_name(products, search_term))
    elif choice == "3":
        category = get_required_text("Category Search: ")
        print_products(search_products_by_category(products, category))
    elif choice == "4":
        vendor_id = get_required_text("Vendor ID: ")
        print_products(search_products_by_vendor(products, vendor_id))
    else:
        print("Invalid search option.")


# Handles editing a product.
# Parameters: products list, transactions list.
# Returns: None.
def handle_edit_product(products, transactions):
    product_id = get_required_text("Product ID to edit: ")
    product = find_product_by_id(products, product_id)

    if product is None:
        print("Product not found.")
        return

    print(product.display_summary())
    print("\nEditable fields:")
    print("name, category, reorder_level, reorder_quantity, unit_price, vendor_id, rarity_or_type, quantity")

    field = get_required_text("Field to edit: ")

    if field == "quantity":
        new_quantity = get_int("New Quantity: ")
        if update_product_quantity(products, transactions, product_id, new_quantity):
            print("Quantity updated.")
        else:
            print("Quantity could not be updated.")
        return

    new_value = get_required_text("New Value: ")

    try:
        if edit_product_field(products, transactions, product_id, field, new_value):
            print("Product updated.")
        else:
            print("Product could not be updated.")
    except ValueError:
        print("Invalid value for selected field.")


# Handles sorting products.
# Parameters: products list.
# Returns: None.
def handle_sort_products(products):
    print("\nSort Products")
    print("1. Sort by Name")
    print("2. Sort by Quantity")
    print("3. Sort by Price")
    print("4. Sort by Vendor")

    choice = input("Choose sort type: ")

    if choice == "1":
        print_products(sort_products_by_name(products))
    elif choice == "2":
        print_products(sort_products_by_quantity(products))
    elif choice == "3":
        print_products(sort_products_by_price(products))
    elif choice == "4":
        print_products(sort_products_by_vendor(products))
    else:
        print("Invalid sort option.")


# Runs the product management submenu.
# Parameters: products list, vendors list, transactions list.
# Returns: None.
def product_menu(products, vendors, transactions):
    while True:
        display_product_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            handle_add_product(products, vendors, transactions)
            pause()
        elif choice == "2":
            print_products(products)
            pause()
        elif choice == "3":
            handle_search_products(products)
            pause()
        elif choice == "4":
            handle_edit_product(products, transactions)
            pause()
        elif choice == "5":
            product_id = get_required_text("Product ID to deactivate: ")
            if deactivate_product(products, transactions, product_id):
                print("Product deactivated.")
            else:
                print("Product not found.")
            pause()
        elif choice == "6":
            handle_sort_products(products)
            pause()
        elif choice == "7":
            break
        else:
            print("Invalid menu choice.")


# Handles adding a new vendor from user input.
# Parameters: vendors list.
# Returns: None.
def handle_add_vendor(vendors):
    print("\nAdd Vendor")

    vendor_id = get_required_text("Vendor ID: ")

    if find_vendor_by_id(vendors, vendor_id):
        print("A vendor with that ID already exists.")
        return

    name = get_required_text("Vendor Name: ")
    contact_name = get_required_text("Contact Name: ")
    phone = get_required_text("Phone: ")
    email = get_required_text("Email: ")
    address = get_required_text("City/State or Address: ")

    vendor = Vendor(vendor_id, name, contact_name, phone, email, address)

    if add_vendor(vendors, vendor):
        print("Vendor added successfully.")
    else:
        print("Vendor could not be added.")


# Handles editing vendor information.
# Parameters: vendors list.
# Returns: None.
def handle_edit_vendor(vendors):
    vendor_id = get_required_text("Vendor ID to edit: ")
    vendor = find_vendor_by_id(vendors, vendor_id)

    if vendor is None:
        print("Vendor not found.")
        return

    print(vendor.display_summary())
    print("Editable fields: name, contact_name, phone, email, address")

    field = get_required_text("Field to edit: ")
    new_value = get_required_text("New Value: ")

    if edit_vendor_field(vendors, vendor_id, field, new_value):
        print("Vendor updated.")
    else:
        print("Vendor could not be updated.")


# Runs the vendor management submenu.
# Parameters: vendors list.
# Returns: None.
def vendor_menu(vendors):
    while True:
        display_vendor_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            handle_add_vendor(vendors)
            pause()
        elif choice == "2":
            print_vendors(vendors)
            pause()
        elif choice == "3":
            search_term = get_required_text("Vendor Name Search: ")
            print_vendors(search_vendors_by_name(vendors, search_term))
            pause()
        elif choice == "4":
            handle_edit_vendor(vendors)
            pause()
        elif choice == "5":
            break
        else:
            print("Invalid menu choice.")


# Handles creating a purchase order from user input.
# Parameters: purchase_orders list, vendors list, products list, transactions list.
# Returns: None.
def handle_create_purchase_order(purchase_orders, vendors, products, transactions):
    print("\nCreate Purchase Order")
    print_vendors(vendors)

    vendor_id = get_required_text("Vendor ID for this order: ")

    if find_vendor_by_id(vendors, vendor_id) is None:
        print("Vendor not found.")
        return

    items = []

    while True:
        product_id = get_required_text("Product ID to order: ")
        product = find_product_by_id(products, product_id)

        if product is None:
            print("Product not found.")
        elif product.vendor_id.lower() != vendor_id.lower():
            print("Warning: This product is assigned to a different vendor.")
            use_anyway = input("Add it anyway? (y/n): ").lower()
            if use_anyway == "y":
                quantity = get_int("Quantity to order: ")
                items.append({
                    "product_id": product.product_id,
                    "quantity": quantity,
                    "unit_cost": product.unit_price
                })
        else:
            quantity = get_int("Quantity to order: ")
            items.append({
                "product_id": product.product_id,
                "quantity": quantity,
                "unit_cost": product.unit_price
            })

        another = input("Add another item? (y/n): ").lower()

        if another != "y":
            break

    if not items:
        print("No items were added. Purchase order was not created.")
        return

    po = create_purchase_order(purchase_orders, vendors, transactions, vendor_id, items)
    print(f"Created purchase order {po.po_number} for ${po.total_cost:.2f}.")


# Handles searching for a purchase order by number.
# Parameters: purchase_orders list.
# Returns: None.
def handle_search_po_by_number(purchase_orders):
    po_number = get_required_text("PO Number: ")
    po = find_po_by_number(purchase_orders, po_number)

    if po:
        print(po.display_summary())
        print("Items:")
        for item in po.items:
            print(f"  {item['product_id']} | Qty: {item['quantity']} | Unit Cost: ${item['unit_cost']:.2f}")
    else:
        print("Purchase order not found.")


# Runs the purchase order submenu.
# Parameters: purchase_orders list, vendors list, products list, transactions list.
# Returns: None.
def purchase_order_menu(purchase_orders, vendors, products, transactions):
    while True:
        display_po_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            handle_create_purchase_order(purchase_orders, vendors, products, transactions)
            pause()
        elif choice == "2":
            print_purchase_orders(purchase_orders)
            pause()
        elif choice == "3":
            handle_search_po_by_number(purchase_orders)
            pause()
        elif choice == "4":
            vendor_id = get_required_text("Vendor ID: ")
            print_purchase_orders([
                po for po in purchase_orders
                if po.vendor_id.lower() == vendor_id.lower()
            ])
            pause()
        elif choice == "5":
            po_number = get_required_text("PO Number to receive: ")
            print(receive_purchase_order(purchase_orders, products, transactions, po_number))
            pause()
        elif choice == "6":
            print_purchase_orders(sort_purchase_orders_by_date(purchase_orders))
            pause()
        elif choice == "7":
            break
        else:
            print("Invalid menu choice.")


# Runs the reports submenu.
# Parameters: products list, purchase_orders list, transactions list.
# Returns: None.
def reports_menu(products, purchase_orders, transactions):
    while True:
        display_reports_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            full_inventory_report(products)
            pause()
        elif choice == "2":
            low_stock_report(products)
            pause()
        elif choice == "3":
            total_inventory_value_report(products)
            pause()
        elif choice == "4":
            open_purchase_orders_report(purchase_orders)
            pause()
        elif choice == "5":
            received_purchase_orders_report(purchase_orders)
            pause()
        elif choice == "6":
            transaction_log_report(transactions)
            pause()
        elif choice == "7":
            reorder_suggestion_report(get_reorder_suggestions(products))
            pause()
        elif choice == "8":
            break
        else:
            print("Invalid menu choice.")


# Runs the main program loop.
# Parameters: none.
# Returns: None.
def main():
    products, vendors, purchase_orders, transactions = load_all_data()

    while True:
        display_main_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            product_menu(products, vendors, transactions)
        elif choice == "2":
            vendor_menu(vendors)
        elif choice == "3":
            purchase_order_menu(purchase_orders, vendors, products, transactions)
        elif choice == "4":
            reports_menu(products, purchase_orders, transactions)
        elif choice == "5":
            save_all_data(products, vendors, purchase_orders, transactions)
            print("Data saved successfully.")
            pause()
        elif choice == "6":
            export_combined_backup(products, vendors, purchase_orders, transactions)
            print("Combined backup exported to data/backup_data.json.")
            pause()
        elif choice == "7":
            save_choice = input("Save before exiting? (y/n): ").lower()

            if save_choice == "y":
                save_all_data(products, vendors, purchase_orders, transactions)
                print("Data saved successfully.")

            print("Goodbye.")
            break
        else:
            print("Invalid menu choice.")


if __name__ == "__main__":
    main()
