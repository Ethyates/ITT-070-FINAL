"""Core inventory, vendor, purchase order, and transaction functions."""

from datetime import date

from models import Product, Vendor, PurchaseOrder, Transaction, current_timestamp


# Finds a product by product ID.
# Parameters: products list, product_id string.
# Returns: Product object or None.
def find_product_by_id(products, product_id):
    for product in products:
        if product.product_id.lower() == product_id.lower():
            return product
    return None


# Finds a vendor by vendor ID.
# Parameters: vendors list, vendor_id string.
# Returns: Vendor object or None.
def find_vendor_by_id(vendors, vendor_id):
    for vendor in vendors:
        if vendor.vendor_id.lower() == vendor_id.lower():
            return vendor
    return None


# Finds a purchase order by PO number.
# Parameters: purchase_orders list, po_number string.
# Returns: PurchaseOrder object or None.
def find_po_by_number(purchase_orders, po_number):
    for po in purchase_orders:
        if po.po_number.lower() == po_number.lower():
            return po
    return None


# Searches products by name.
# Parameters: products list, search_term string.
# Returns: list of matching Product objects.
def search_products_by_name(products, search_term):
    return [
        product for product in products
        if search_term.lower() in product.name.lower()
    ]


# Searches products by category.
# Parameters: products list, category string.
# Returns: list of matching Product objects.
def search_products_by_category(products, category):
    return [
        product for product in products
        if category.lower() in product.category.lower()
    ]


# Searches products by vendor ID.
# Parameters: products list, vendor_id string.
# Returns: list of matching Product objects.
def search_products_by_vendor(products, vendor_id):
    return [
        product for product in products
        if product.vendor_id.lower() == vendor_id.lower()
    ]


# Searches vendors by name.
# Parameters: vendors list, search_term string.
# Returns: list of matching Vendor objects.
def search_vendors_by_name(vendors, search_term):
    return [
        vendor for vendor in vendors
        if search_term.lower() in vendor.name.lower()
    ]


# Searches purchase orders by vendor ID.
# Parameters: purchase_orders list, vendor_id string.
# Returns: list of matching PurchaseOrder objects.
def search_purchase_orders_by_vendor(purchase_orders, vendor_id):
    return [
        po for po in purchase_orders
        if po.vendor_id.lower() == vendor_id.lower()
    ]


# Sorts products by name.
# Parameters: products list.
# Returns: sorted list of Product objects.
def sort_products_by_name(products):
    return sorted(products, key=lambda product: product.name.lower())


# Sorts products by quantity.
# Parameters: products list.
# Returns: sorted list of Product objects.
def sort_products_by_quantity(products):
    return sorted(products, key=lambda product: product.quantity)


# Sorts products by unit price.
# Parameters: products list.
# Returns: sorted list of Product objects.
def sort_products_by_price(products):
    return sorted(products, key=lambda product: product.unit_price)


# Sorts products by vendor.
# Parameters: products list.
# Returns: sorted list of Product objects.
def sort_products_by_vendor(products):
    return sorted(products, key=lambda product: product.vendor_id.lower())


# Sorts purchase orders by date created.
# Parameters: purchase_orders list.
# Returns: sorted list of PurchaseOrder objects.
def sort_purchase_orders_by_date(purchase_orders):
    return sorted(purchase_orders, key=lambda po: po.date_created)


# Creates the next transaction ID.
# Parameters: transactions list.
# Returns: transaction ID string.
def generate_transaction_id(transactions):
    highest = 0

    for transaction in transactions:
        try:
            number = int(transaction.transaction_id.replace("TX", ""))
            if number > highest:
                highest = number
        except ValueError:
            continue

    return f"TX{highest + 1:04d}"


# Adds a transaction entry to the transaction list.
# Parameters: transactions list, action_type string, product_id string, quantity_change integer, note string.
# Returns: Transaction object.
def add_transaction(transactions, action_type, product_id, quantity_change, note):
    transaction = Transaction(
        generate_transaction_id(transactions),
        current_timestamp(),
        action_type,
        product_id,
        quantity_change,
        note
    )
    transactions.append(transaction)
    return transaction


# Generates the next purchase order number.
# Parameters: purchase_orders list.
# Returns: PO number string.
def generate_po_number(purchase_orders):
    highest = 1000

    for po in purchase_orders:
        try:
            number = int(po.po_number.replace("PO", ""))
            if number > highest:
                highest = number
        except ValueError:
            continue

    return f"PO{highest + 1}"


# Adds a product to the products list.
# Parameters: products list, transactions list, product object.
# Returns: True if added, False if duplicate ID.
def add_product(products, transactions, product):
    if find_product_by_id(products, product.product_id) is not None:
        return False

    products.append(product)
    add_transaction(
        transactions,
        "ADD_PRODUCT",
        product.product_id,
        product.quantity,
        f"Created product record for {product.name}."
    )
    return True


# Updates a product quantity manually.
# Parameters: products list, transactions list, product_id string, new_quantity integer.
# Returns: True if updated, False if product not found.
def update_product_quantity(products, transactions, product_id, new_quantity):
    product = find_product_by_id(products, product_id)

    if product is None:
        return False

    old_quantity = product.quantity
    change = new_quantity - old_quantity
    product.quantity = new_quantity

    add_transaction(
        transactions,
        "MANUAL_ADJUSTMENT",
        product.product_id,
        change,
        f"Quantity changed from {old_quantity} to {new_quantity}."
    )
    return True


# Deactivates a product without deleting its history.
# Parameters: products list, transactions list, product_id string.
# Returns: True if deactivated, False if product not found.
def deactivate_product(products, transactions, product_id):
    product = find_product_by_id(products, product_id)

    if product is None:
        return False

    product.active = False
    add_transaction(
        transactions,
        "DEACTIVATE_PRODUCT",
        product.product_id,
        0,
        f"{product.name} was marked inactive."
    )
    return True


# Edits basic product details.
# Parameters: products list, transactions list, product_id string, field string, new_value.
# Returns: True if edited, False if product or field is invalid.
def edit_product_field(products, transactions, product_id, field, new_value):
    product = find_product_by_id(products, product_id)

    if product is None:
        return False

    editable_fields = [
        "name",
        "category",
        "reorder_level",
        "reorder_quantity",
        "unit_price",
        "vendor_id",
        "rarity_or_type"
    ]

    if field not in editable_fields:
        return False

    old_value = getattr(product, field)

    if field in ["reorder_level", "reorder_quantity"]:
        new_value = int(new_value)
    elif field == "unit_price":
        new_value = float(new_value)

    setattr(product, field, new_value)

    add_transaction(
        transactions,
        "EDIT_PRODUCT",
        product.product_id,
        0,
        f"Changed {field} from {old_value} to {new_value}."
    )
    return True


# Adds a vendor to the vendors list.
# Parameters: vendors list, vendor object.
# Returns: True if added, False if duplicate ID.
def add_vendor(vendors, vendor):
    if find_vendor_by_id(vendors, vendor.vendor_id) is not None:
        return False

    vendors.append(vendor)
    return True


# Edits a vendor field.
# Parameters: vendors list, vendor_id string, field string, new_value string.
# Returns: True if edited, False if vendor or field is invalid.
def edit_vendor_field(vendors, vendor_id, field, new_value):
    vendor = find_vendor_by_id(vendors, vendor_id)

    if vendor is None:
        return False

    editable_fields = ["name", "contact_name", "phone", "email", "address"]

    if field not in editable_fields:
        return False

    setattr(vendor, field, new_value)
    return True


# Calculates the total cost of a purchase order item list.
# Parameters: items list.
# Returns: total cost float.
def calculate_po_total(items):
    total = 0

    for item in items:
        total += item["quantity"] * item["unit_cost"]

    return round(total, 2)


# Creates and stores a purchase order.
# Parameters: purchase_orders list, vendors list, transactions list, vendor_id string, items list.
# Returns: PurchaseOrder object or None if vendor does not exist.
def create_purchase_order(purchase_orders, vendors, transactions, vendor_id, items):
    if find_vendor_by_id(vendors, vendor_id) is None:
        return None

    po = PurchaseOrder(
        generate_po_number(purchase_orders),
        vendor_id,
        str(date.today()),
        items,
        calculate_po_total(items),
        "OPEN"
    )

    purchase_orders.append(po)

    for item in items:
        add_transaction(
            transactions,
            "CREATE_PO",
            item["product_id"],
            0,
            f"{po.po_number} ordered {item['quantity']} units."
        )

    return po


# Marks a purchase order as received and updates product quantities.
# Parameters: purchase_orders list, products list, transactions list, po_number string.
# Returns: status message string.
def receive_purchase_order(purchase_orders, products, transactions, po_number):
    po = find_po_by_number(purchase_orders, po_number)

    if po is None:
        return "Purchase order was not found."

    if po.status == "RECEIVED":
        return "This purchase order has already been received."

    for item in po.items:
        product = find_product_by_id(products, item["product_id"])

        if product is not None:
            product.quantity += item["quantity"]
            add_transaction(
                transactions,
                "RECEIVE_PO",
                product.product_id,
                item["quantity"],
                f"Received {item['quantity']} units from {po.po_number}."
            )

    po.status = "RECEIVED"
    return f"{po.po_number} was received and inventory was updated."


# Gets products that are active and at or below their reorder level.
# Parameters: products list.
# Returns: list of low-stock Product objects.
def get_low_stock_products(products):
    return [
        product for product in products
        if product.active and product.quantity <= product.reorder_level
    ]


# Builds reorder suggestions from low-stock products.
# Parameters: products list.
# Returns: list of dictionaries with reorder suggestion details.
def get_reorder_suggestions(products):
    suggestions = []

    for product in get_low_stock_products(products):
        suggestions.append({
            "product_id": product.product_id,
            "name": product.name,
            "vendor_id": product.vendor_id,
            "current_quantity": product.quantity,
            "reorder_quantity": product.reorder_quantity,
            "estimated_cost": round(product.reorder_quantity * product.unit_price, 2)
        })

    return suggestions
