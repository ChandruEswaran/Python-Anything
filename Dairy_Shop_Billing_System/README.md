# Dairy Shop Billing System

I'll build this as a complete, intermediate-level Python console application, following the modular approach we used in your previous projects. Made for the everyday rhythm of a small shop, this command-line system connects customers, products, billing, and stock in one place.

These are sample prices for testing, not current market prices. GST rates will be configurable per product rather than hardcoded.

## Features we are going to develop
| Module | Functionalities |
|---|---|
| Customer | `Add, view and search customers` |
| Products | `Add products, update price and stock, view products` |
| Billing | `Select customer, add multiple products, calculate bill` |
| GST | `Product-wise GST percentage and tax calculation` |
| Invoice | `Generate unique invoice number and print bill` |
| Inventory | `Automatically reduce stock after successful billing` |
| Reports | `Daily sales, invoice history and low-stock report` |

> Important billing rule: We'll treat the product price as GST-exclusive. For example, if a product costs ₹100 and its GST rate is 5%, the bill total will be ₹105.

I'll also use database transactions. This means the invoice, invoice items and stock reduction will either all succeed together or all be rolled back if something fails.

Example products:
- Milk – ₹30 / litre
- Curd – ₹40 / kg
- Ghee – ₹550 / litre
- Butter – ₹60 / packet
- Paneer – ₹100 / packet

## What it can do

- Manage customer and product records
- Update prices and stock quantities
- Create customer bills and keep invoice history
- Review daily sales and low-stock reports

### Explanation of the important billing logic:
1. Cart: Stores selected products and quantities temporarily in a Python dictionary.
2. Stock validation: Checks available stock before adding a product to the cart.
3. Subtotal: quantity × unit price.
4. GST: subtotal × GST percentage / 100.
5. Grand total: subtotal + GST.
6. Invoice generation: Creates a unique invoice number using the current timestamp and a random code.
7. Transaction: Saves invoice details, invoice items and stock changes together.
   
> The with connection: transaction is especially important. If stock changes fail, the invoice insertion and item insertion are rolled back too.

## Sample execution

```
=======================================================
       DAIRY SHOP BILLING MANAGEMENT SYSTEM
=======================================================
1. Add Customer
2. View Customers
3. Add Product
4. View Products
5. Update Product Price and Stock
6. Create Customer Bill
7. Daily Sales Report
8. Invoice History
9. Low Stock Report
10. Exit
=======================================================
Enter Your Choice (1-10):
```

### Step 1 – Register a customer

```
========== ADD CUSTOMER ==========

Enter Customer Name: Arun
Enter Phone Number: 9876543210
Enter Address: Coimbatore

Customer registered successfully!
Customer ID: 1
```

### Step 2 – Add dairy products

| Product | Unit | Price | Stock | GST |
|---|---|---|---|---|
| Milk | `Litre` | ₹30 | 100 | 5% |
| Curd | `Kg` | ₹40 | 50 | 5% |
| Ghee | `Litre` | ₹550 | 20 | 12% |
| Butter | `Packet` | ₹60 | 30 | 5% |
| Paneer | `Packet` | ₹100 | 25 | 5% |

### Step 3 – Generate a customer bill

```
========== CREATE BILL ==========

Available Customers:

1. Arun - 9876543210

Enter Customer ID: 1

Available Products:

ID   PRODUCT             UNIT        PRICE       STOCK       GST
----------------------------------------------------------------------
1    Milk                Litre       30.00       100.00      5.00
2    Curd                Kg          40.00       50.00       5.00
3    Ghee                Litre       550.00      20.00       12.00

Enter Product ID (0 to finish): 1
Enter Quantity (Litre): 2

Product added to cart!

Enter Product ID (0 to finish): 2
Enter Quantity (Kg): 1

Product added to cart!

Enter Product ID (0 to finish): 0
```

### Step 4 – Bill calculation

> ### Dairy Shop Invoice

```text
 Invoice                                          INV-20261104-AB12
 Customer                                                      Arun
 ------------------------------------------------------------------
 Product                        Qty                          Amount
 ------------------------------------------------------------------
 Milk                           2 L                          ₹60.00
 Curd                           1 Kg                         ₹40.00
 ------------------------------------------------------------------
 Subtotal                                                   ₹100.00
 GST                                                          ₹5.00
 ------------------------------------------------------------------
 Grand Total                                                ₹105.00
 ```

> *Illustrative invoice. Invoice number and date are generated at runtime. And the application then asks for the payment method and billing confirmation.*

## Run it

From this folder, run:

```bash
python main.py
```

Python 3 is required; no third-party packages are needed. SQLite tables are initialized automatically. The local database is created under `database/`.
