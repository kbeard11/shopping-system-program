# shopping-system-program
A Python shopping cart system with product catalogue browsing, record entry, sorting, and total cost calculation.

## Overview
This project is a Python‑based command‑line shopping cart system that allows users to browse a product catalogue, add purchase records, view and sort their shopping history, and calculate total costs. The program includes input validation, formatted output tables, membership discounts, and shipping fee calculations.

It is designed as a practical exercise in Python programming fundamentals, including lists, loops, string manipulation, validation logic, and modular function design.

## Features
### Product Catalogue
- 40 predefined products
- Product codes, names, and prices
- Displayed in a clean two‑column table

### Record Entry
Users can enter:
- Membership status (Yes/No)
- Product code
- Quantity
- Shipping method (Delivery or Pick‑up)
The program validates all inputs before accepting them.

### Cost Calculation
Each record includes:
- Unit price
- Quantity
- Shipping fee
- Membership discount (10% for members)
- Final cost (rounded to 2 decimals)

### Record Management
- View all shopping records in a formatted table
- Sort records by product code
- Merge duplicate product codes (quantities and costs combined)
- Display total cost across all records

### Menu‑Driven Interface
The user navigates through:
1. Show Catalogue
2. Add Record
3. Show Records
4. Sort Records
5. Exit

## How It Works
The program uses three global lists:
- product_list
- price_list
- product_code
Each shopping record is stored as a semicolon‑separated string in shopping_record_list. Functions handle catalogue display, validation, record creation, sorting, and cost calculation.

The main menu loop (main()) routes the user to the appropriate functionality based on their selection.

## Future Improvements
Add file saving/loading for persistent records
Add search functionality for products
Add editing or deleting existing records
Add unit tests for validation functions

## Why I Built This
This project demonstrates practical Python skills including input validation, list manipulation, formatted output, and modular program design. It serves as a foundational exercise in building interactive CLI applications and managing structured data.

## License
MIT License
