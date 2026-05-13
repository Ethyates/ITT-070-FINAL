"""Save and load functions for JSON data files."""

import json
from pathlib import Path

from models import Product, Vendor, PurchaseOrder, Transaction


DATA_FOLDER = Path("data")


# Creates the data folder if it does not already exist.
# Parameters: none.
# Returns: None.
def ensure_data_folder():
    DATA_FOLDER.mkdir(exist_ok=True)


# Saves a list of objects to a JSON file.
# Parameters: filename string, objects list.
# Returns: None.
def save_objects(filename, objects):
    ensure_data_folder()
    path = DATA_FOLDER / filename

    with open(path, "w", encoding="utf-8") as file:
        json.dump([item.to_dict() for item in objects], file, indent=4)


# Loads products from a JSON file.
# Parameters: filename string.
# Returns: list of Product objects.
def load_products(filename="products.json"):
    path = DATA_FOLDER / filename

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        return [Product.from_dict(item) for item in data]
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error: Product data file is not valid JSON.")
        return []


# Loads vendors from a JSON file.
# Parameters: filename string.
# Returns: list of Vendor objects.
def load_vendors(filename="vendors.json"):
    path = DATA_FOLDER / filename

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        return [Vendor.from_dict(item) for item in data]
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error: Vendor data file is not valid JSON.")
        return []


# Loads purchase orders from a JSON file.
# Parameters: filename string.
# Returns: list of PurchaseOrder objects.
def load_purchase_orders(filename="purchase_orders.json"):
    path = DATA_FOLDER / filename

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        return [PurchaseOrder.from_dict(item) for item in data]
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error: Purchase order data file is not valid JSON.")
        return []


# Loads transactions from a JSON file.
# Parameters: filename string.
# Returns: list of Transaction objects.
def load_transactions(filename="transactions.json"):
    path = DATA_FOLDER / filename

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        return [Transaction.from_dict(item) for item in data]
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error: Transaction data file is not valid JSON.")
        return []


# Saves all program data into separate JSON files.
# Parameters: products list, vendors list, purchase_orders list, transactions list.
# Returns: None.
def save_all_data(products, vendors, purchase_orders, transactions):
    save_objects("products.json", products)
    save_objects("vendors.json", vendors)
    save_objects("purchase_orders.json", purchase_orders)
    save_objects("transactions.json", transactions)


# Loads all program data from separate JSON files.
# Parameters: none.
# Returns: tuple containing products, vendors, purchase_orders, transactions.
def load_all_data():
    products = load_products()
    vendors = load_vendors()
    purchase_orders = load_purchase_orders()
    transactions = load_transactions()
    return products, vendors, purchase_orders, transactions


# Exports a combined backup JSON file.
# Parameters: products list, vendors list, purchase_orders list, transactions list, filename string.
# Returns: None.
def export_combined_backup(products, vendors, purchase_orders, transactions, filename="backup_data.json"):
    ensure_data_folder()
    path = DATA_FOLDER / filename

    backup = {
        "products": [product.to_dict() for product in products],
        "vendors": [vendor.to_dict() for vendor in vendors],
        "purchase_orders": [po.to_dict() for po in purchase_orders],
        "transactions": [transaction.to_dict() for transaction in transactions]
    }

    with open(path, "w", encoding="utf-8") as file:
        json.dump(backup, file, indent=4)
