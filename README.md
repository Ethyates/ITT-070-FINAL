# Arcane Shelf Cards & Collectibles Inventory System

## Project Description

Arcane Shelf Cards & Collectibles is a console-based inventory and purchase order system for a small anime and trading card shop. The store sells sealed Magic: The Gathering products, high-end MTG singles, Pokémon products, Yu-Gi-Oh products, card accessories, anime figures, and older manga volumes.

The program allows the store to track products, vendors, stock levels, purchase orders, shipments, reports, and transaction history. It is built as a multi-file Python project and saves data using JSON files.

## Features

- Add, view, search, edit, and deactivate products
- Add, view, search, and edit vendors
- Create purchase orders with multiple products
- Calculate purchase order totals
- View open and received purchase orders
- Receive shipments and automatically update inventory quantities
- Prevent duplicate receiving of the same purchase order
- Search products by ID, name, category, and vendor
- Search vendors by name
- Search purchase orders by number or vendor
- Sort products by name, quantity, price, and vendor
- Sort purchase orders by date
- Save and load data using JSON
- Export a combined backup JSON file
- Generate inventory and purchase order reports
- Track inventory changes with a transaction log

## Original Extra Feature

The original feature added beyond the required assignment features is a transaction log.

The transaction log records important inventory events such as product creation, product edits, manual quantity adjustments, purchase order creation, purchase order receiving, and product deactivation. This makes the program more realistic because a business would need to know why stock quantities changed instead of only seeing the current number.

## Required Files

The project includes the required files:

- `main.py`
- `models.py`
- `inventory_manager.py`
- `file_manager.py`
- `reports.py`
- `README.md`
- `reflection.md`
- `sample_data.json`
- `code_explanation.txt`

The project also includes additional JSON files in the `data` folder:

- `products.json`
- `vendors.json`
- `purchase_orders.json`
- `transactions.json`
- `backup_data.json`

## How to Run the Program

1. Make sure Python is installed.
2. Download or clone this repository.
3. Open a terminal or command prompt in the project folder.
4. Run:

```bash
python main.py
```

5. Use the dashboard menu to manage products, vendors, purchase orders, reports, saving, and exporting.

## How Data Is Stored

The program stores data in JSON files inside the `data` folder.

- `products.json` stores all product records.
- `vendors.json` stores all vendor records.
- `purchase_orders.json` stores all purchase order records.
- `transactions.json` stores the transaction log.
- `backup_data.json` stores a combined backup export.

Inside the program, products, vendors, purchase orders, and transactions are loaded as objects. When the program saves data, each object is converted into a dictionary using its `to_dict()` method. When data is loaded, each dictionary is converted back into an object using a `from_dict()` class method.

## Sample Dataset

The sample data represents an anime/card shop with:

- More than 25 products
- More than 6 vendors
- More than 8 purchase orders
- More than 5 product categories

Product categories include sealed MTG products, MTG singles, Pokémon TCG, Yu-Gi-Oh TCG, card accessories, anime figures, and manga/light novels.

## Notes

This project is designed to be understandable and maintainable. Program logic is separated across multiple files so that each file has a clear responsibility.
