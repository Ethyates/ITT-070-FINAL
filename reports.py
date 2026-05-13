"""Report functions for the inventory system."""


# Prints a section divider for report output.
# Parameters: title string.
# Returns: None.
def print_report_header(title):
    print("\n" + "=" * 90)
    print(title)
    print("=" * 90)


# Prints every active product in inventory.
# Parameters: products list.
# Returns: None.
def full_inventory_report(products):
    print_report_header("FULL INVENTORY REPORT")

    for product in products:
        if product.active:
            print(product.display_summary())


# Prints all products that are at or below reorder level.
# Parameters: products list.
# Returns: None.
def low_stock_report(products):
    print_report_header("LOW-STOCK REPORT")

    found = False

    for product in products:
        if product.active and product.quantity <= product.reorder_level:
            print(
                f"{product.product_id:<8} | {product.name:<45} | "
                f"Qty: {product.quantity:<4} | Reorder Level: {product.reorder_level:<4} | "
                f"Suggested Order: {product.reorder_quantity}"
            )
            found = True

    if not found:
        print("No low-stock products found.")


# Prints the total dollar value of active inventory.
# Parameters: products list.
# Returns: None.
def total_inventory_value_report(products):
    print_report_header("TOTAL INVENTORY VALUE REPORT")

    total_value = 0

    for product in products:
        if product.active:
            product_value = product.quantity * product.unit_price
            total_value += product_value
            print(
                f"{product.product_id:<8} | {product.name:<45} | "
                f"Qty: {product.quantity:<4} | Value: ${product_value:>9.2f}"
            )

    print("-" * 90)
    print(f"Total Inventory Value: ${total_value:,.2f}")


# Prints purchase orders that have not been received.
# Parameters: purchase_orders list.
# Returns: None.
def open_purchase_orders_report(purchase_orders):
    print_report_header("OPEN PURCHASE ORDERS REPORT")

    found = False

    for po in purchase_orders:
        if po.status == "OPEN":
            print(po.display_summary())
            found = True

    if not found:
        print("No open purchase orders found.")


# Prints purchase orders that have been received.
# Parameters: purchase_orders list.
# Returns: None.
def received_purchase_orders_report(purchase_orders):
    print_report_header("RECEIVED PURCHASE ORDERS REPORT")

    found = False

    for po in purchase_orders:
        if po.status == "RECEIVED":
            print(po.display_summary())
            found = True

    if not found:
        print("No received purchase orders found.")


# Prints transaction log entries.
# Parameters: transactions list.
# Returns: None.
def transaction_log_report(transactions):
    print_report_header("TRANSACTION LOG REPORT")

    if not transactions:
        print("No transactions found.")
        return

    for transaction in transactions:
        print(transaction.display_summary())


# Prints estimated restock costs for low-stock products.
# Parameters: reorder_suggestions list.
# Returns: None.
def reorder_suggestion_report(reorder_suggestions):
    print_report_header("REORDER SUGGESTION REPORT")

    if not reorder_suggestions:
        print("No reorder suggestions needed.")
        return

    total_estimated_cost = 0

    for suggestion in reorder_suggestions:
        total_estimated_cost += suggestion["estimated_cost"]
        print(
            f"{suggestion['product_id']:<8} | {suggestion['name']:<45} | "
            f"Vendor: {suggestion['vendor_id']:<6} | Current Qty: {suggestion['current_quantity']:<4} | "
            f"Order Qty: {suggestion['reorder_quantity']:<4} | Est. Cost: ${suggestion['estimated_cost']:>8.2f}"
        )

    print("-" * 90)
    print(f"Estimated Restock Cost: ${total_estimated_cost:,.2f}")
