"""Model classes for Arcane Shelf Cards & Collectibles inventory system."""

from datetime import datetime


class Product:
    # Creates a product object.
    # Parameters: product_id, name, category, quantity, reorder_level, reorder_quantity,
    # unit_price, vendor_id, active, rarity_or_type.
    # Returns: None.
    def __init__(
        self,
        product_id,
        name,
        category,
        quantity,
        reorder_level,
        reorder_quantity,
        unit_price,
        vendor_id,
        active=True,
        rarity_or_type="Standard"
    ):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.quantity = quantity
        self.reorder_level = reorder_level
        self.reorder_quantity = reorder_quantity
        self.unit_price = unit_price
        self.vendor_id = vendor_id
        self.active = active
        self.rarity_or_type = rarity_or_type

    # Converts a Product object into a dictionary for JSON saving.
    # Parameters: none.
    # Returns: dictionary version of the product.
    def to_dict(self):
        return {
            "product_id": self.product_id,
            "name": self.name,
            "category": self.category,
            "quantity": self.quantity,
            "reorder_level": self.reorder_level,
            "reorder_quantity": self.reorder_quantity,
            "unit_price": self.unit_price,
            "vendor_id": self.vendor_id,
            "active": self.active,
            "rarity_or_type": self.rarity_or_type
        }

    # Creates a Product object from a dictionary loaded from JSON.
    # Parameters: data dictionary.
    # Returns: Product object.
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["product_id"],
            data["name"],
            data["category"],
            int(data["quantity"]),
            int(data["reorder_level"]),
            int(data["reorder_quantity"]),
            float(data["unit_price"]),
            data["vendor_id"],
            bool(data.get("active", True)),
            data.get("rarity_or_type", "Standard")
        )

    # Displays product information in one readable line.
    # Parameters: none.
    # Returns: formatted string.
    def display_summary(self):
        status = "Active" if self.active else "Inactive"
        return (
            f"{self.product_id:<8} | {self.name:<45} | {self.category:<22} | "
            f"Qty: {self.quantity:<4} | ${self.unit_price:>8.2f} | {status}"
        )


class Vendor:
    # Creates a vendor object.
    # Parameters: vendor_id, name, contact_name, phone, email, address.
    # Returns: None.
    def __init__(self, vendor_id, name, contact_name, phone, email, address):
        self.vendor_id = vendor_id
        self.name = name
        self.contact_name = contact_name
        self.phone = phone
        self.email = email
        self.address = address

    # Converts a Vendor object into a dictionary for JSON saving.
    # Parameters: none.
    # Returns: dictionary version of the vendor.
    def to_dict(self):
        return {
            "vendor_id": self.vendor_id,
            "name": self.name,
            "contact_name": self.contact_name,
            "phone": self.phone,
            "email": self.email,
            "address": self.address
        }

    # Creates a Vendor object from a dictionary loaded from JSON.
    # Parameters: data dictionary.
    # Returns: Vendor object.
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["vendor_id"],
            data["name"],
            data["contact_name"],
            data["phone"],
            data["email"],
            data["address"]
        )

    # Displays vendor information in one readable line.
    # Parameters: none.
    # Returns: formatted string.
    def display_summary(self):
        return f"{self.vendor_id:<8} | {self.name:<30} | {self.contact_name:<20} | {self.email}"


class PurchaseOrder:
    # Creates a purchase order object.
    # Parameters: po_number, vendor_id, date_created, items, total_cost, status.
    # Returns: None.
    def __init__(self, po_number, vendor_id, date_created, items, total_cost, status="OPEN"):
        self.po_number = po_number
        self.vendor_id = vendor_id
        self.date_created = date_created
        self.items = items
        self.total_cost = total_cost
        self.status = status

    # Converts a PurchaseOrder object into a dictionary for JSON saving.
    # Parameters: none.
    # Returns: dictionary version of the purchase order.
    def to_dict(self):
        return {
            "po_number": self.po_number,
            "vendor_id": self.vendor_id,
            "date_created": self.date_created,
            "items": self.items,
            "total_cost": self.total_cost,
            "status": self.status
        }

    # Creates a PurchaseOrder object from a dictionary loaded from JSON.
    # Parameters: data dictionary.
    # Returns: PurchaseOrder object.
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["po_number"],
            data["vendor_id"],
            data["date_created"],
            data["items"],
            float(data["total_cost"]),
            data.get("status", "OPEN")
        )

    # Displays purchase order information in one readable line.
    # Parameters: none.
    # Returns: formatted string.
    def display_summary(self):
        return (
            f"{self.po_number:<8} | Vendor: {self.vendor_id:<6} | Date: {self.date_created:<10} | "
            f"Items: {len(self.items):<2} | Total: ${self.total_cost:>8.2f} | {self.status}"
        )


class Transaction:
    # Creates a transaction log entry.
    # Parameters: transaction_id, timestamp, action_type, product_id, quantity_change, note.
    # Returns: None.
    def __init__(self, transaction_id, timestamp, action_type, product_id, quantity_change, note):
        self.transaction_id = transaction_id
        self.timestamp = timestamp
        self.action_type = action_type
        self.product_id = product_id
        self.quantity_change = quantity_change
        self.note = note

    # Converts a Transaction object into a dictionary for JSON saving.
    # Parameters: none.
    # Returns: dictionary version of the transaction.
    def to_dict(self):
        return {
            "transaction_id": self.transaction_id,
            "timestamp": self.timestamp,
            "action_type": self.action_type,
            "product_id": self.product_id,
            "quantity_change": self.quantity_change,
            "note": self.note
        }

    # Creates a Transaction object from a dictionary loaded from JSON.
    # Parameters: data dictionary.
    # Returns: Transaction object.
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["transaction_id"],
            data["timestamp"],
            data["action_type"],
            data["product_id"],
            int(data["quantity_change"]),
            data["note"]
        )

    # Displays transaction information in one readable line.
    # Parameters: none.
    # Returns: formatted string.
    def display_summary(self):
        return (
            f"{self.transaction_id:<8} | {self.timestamp:<19} | {self.action_type:<18} | "
            f"{self.product_id:<8} | Qty Change: {self.quantity_change:<4} | {self.note}"
        )


# Creates a timestamp string for transaction entries.
# Parameters: none.
# Returns: current timestamp string.
def current_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
