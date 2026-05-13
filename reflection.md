# Project Reflection

## What part of the project was hardest?

The hardest part of this project was organizing the program so that it worked like one connected system instead of a group of separate menus. At first, it would be easy to think of products, vendors, purchase orders, and reports as separate sections. However, the real challenge is that they all depend on each other. A product belongs to a vendor, a purchase order uses both a vendor and products, and receiving a purchase order changes product quantities. I had to think carefully about how data should move between files and functions without putting too much logic in one place.

Another difficult part was keeping the purchase order system realistic. A purchase order needed to store more than just a number and a vendor. It also needed to store multiple ordered items, each with a product ID, quantity, and unit cost. This made the program more useful because one purchase order can contain several products from the same vendor. It also made receiving shipments more realistic because the program loops through each item on the order and updates each matching product.

## What bug took the longest to solve?

The bug that took the longest to think through was preventing duplicate receiving. If a purchase order is received more than once, the inventory quantities would be increased multiple times by mistake. That would make the inventory report inaccurate. To solve this, the program checks the purchase order status before updating inventory. If the status is already `RECEIVED`, the function returns a message and does not change any product quantities. This prevents the same shipment from being counted twice.

Another related issue was making sure the program checks whether a purchase order exists before trying to receive it. If the user enters an invalid PO number, the program returns a message instead of crashing.

## How did you organize your code across multiple files?

I organized the project by giving each file a specific responsibility. The `models.py` file contains the custom classes: `Product`, `Vendor`, `PurchaseOrder`, and `Transaction`. These classes define the main objects used by the program.

The `inventory_manager.py` file contains most of the business logic. This includes searching, sorting, adding products, adding vendors, creating purchase orders, receiving shipments, and creating transaction log entries.

The `file_manager.py` file handles saving and loading JSON data. I kept file input and output separate so that the rest of the program does not need to know the details of how JSON is written or read.

The `reports.py` file contains report functions, such as the full inventory report, low-stock report, total inventory value report, open purchase orders report, and received purchase orders report.

The `main.py` file controls the dashboard menu and user input. It calls functions from the other files instead of trying to do all the work itself.

## How does your save/load system work?

The save/load system uses JSON files stored in the `data` folder. Products, vendors, purchase orders, and transactions are each stored in separate JSON files. This makes the data easier to inspect and keeps each type of record organized.

When the program saves data, it uses each object’s `to_dict()` method to convert the object into a dictionary. That dictionary can then be saved to JSON. When the program loads data, it reads the JSON dictionaries and uses `from_dict()` class methods to rebuild the original objects. This lets the program use real classes while still storing data in a simple file format.

## What would you improve if you had another week?

If I had another week, I would improve the user interface and add more advanced filtering. The current console menu works, but I could make the output more polished and easier to scan. I would also add stronger validation for email addresses, phone numbers, and product categories.

I would also improve the purchase order workflow by allowing partial receiving. In the current version, receiving a purchase order marks the whole order as received. In a real business, some shipments might arrive with only part of the order. Adding partial shipment receiving would make the system more realistic, but it would also make the program more complex.

Finally, I would add export options for reports so the store could save inventory reports as text files. This would make it easier to print reports or share them outside the program.
