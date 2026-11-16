
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

from datetime import datetime

import secrets
import sqlite3

from database import get_connection


class Billing:

    @staticmethod
    def money(value):

        return Decimal(str(value)).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )

    @staticmethod
    def generate_invoice_number():

        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

        random_code = secrets.token_hex(2).upper()

        return f"INV-{timestamp}-{random_code}"

    @staticmethod
    def create_bill():

        print("\n========== CREATE BILL ==========")

        connection = get_connection()

        try:

            cursor = connection.cursor()

            # Step 1: Select customer
            cursor.execute("""
                SELECT customer_id, customer_name, phone
                FROM customers
                ORDER BY customer_id
            """)

            customers = cursor.fetchall()

            if not customers:

                print("Please register a customer first!")
                return

            print("\nAvailable Customers:")

            for customer in customers:

                print(
                    f"{customer['customer_id']}. "
                    f"{customer['customer_name']} - "
                    f"{customer['phone'] or 'No phone'}"
                )

            try:

                customer_id = int(
                    input("\nEnter Customer ID: ")
                )

            except ValueError:

                print("Invalid customer ID!")
                return

            cursor.execute("""
                SELECT *
                FROM customers
                WHERE customer_id = ?
            """, (customer_id,))

            customer = cursor.fetchone()

            if not customer:

                print("Customer not found!")
                return

            # Step 2: Build cart
            cart = {}

            while True:

                cursor.execute("""
                    SELECT *
                    FROM products
                    WHERE is_active = 1
                    ORDER BY product_id
                """)

                products = cursor.fetchall()

                if not products:

                    print("No products available!")
                    return

                print("\nAvailable Products:")

                print(
                    f"\n{'ID':<5}"
                    f"{'PRODUCT':<20}"
                    f"{'UNIT':<12}"
                    f"{'PRICE':<12}"
                    f"{'STOCK':<12}"
                    f"{'GST':<8}"
                )

                print("-" * 70)

                for product in products:

                    print(
                        f"{product['product_id']:<5}"
                        f"{product['product_name']:<20}"
                        f"{product['unit']:<12}"
                        f"{product['price']:<12.2f}"
                        f"{product['stock_qty']:<12.2f}"
                        f"{product['gst_percent']:<8.2f}"
                    )

                choice = input(
                    "\nEnter Product ID (0 to finish): "
                ).strip()

                if choice == "0":
                    break

                try:

                    product_id = int(choice)

                except ValueError:

                    print("Invalid product ID!")
                    continue

                cursor.execute("""
                    SELECT *
                    FROM products
                    WHERE product_id = ?
                      AND is_active = 1
                """, (product_id,))

                product = cursor.fetchone()

                if not product:

                    print("Product not found!")
                    continue

                try:

                    quantity = Decimal(
                        input(
                            f"Enter Quantity ({product['unit']}): "
                        ).strip()
                    )

                    if not quantity.is_finite():
                        raise ValueError()

                    if quantity <= 0:
                        print("Quantity must be greater than zero!")
                        continue

                except (InvalidOperation, ValueError):

                    print("Enter a valid quantity!")
                    continue

                already_added = cart.get(
                    product_id,
                    {"quantity": Decimal("0")}
                )["quantity"]

                total_quantity = already_added + quantity

                if total_quantity > Decimal(
                    str(product["stock_qty"])
                ):

                    print("Insufficient stock!")

                    continue

                cart[product_id] = {
                    "product_name": product["product_name"],
                    "unit": product["unit"],
                    "price": Decimal(str(product["price"])),
                    "gst": Decimal(str(product["gst_percent"])),
                    "quantity": total_quantity
                }

                print("Product added to cart!")

            if not cart:

                print("No products selected. Billing cancelled.")
                return

            # Step 3: Calculate bill
            subtotal = Decimal("0.00")
            total_gst = Decimal("0.00")

            bill_items = []

            print("\n========== BILL SUMMARY ==========")

            print("Customer:", customer["customer_name"])

            print("-" * 90)

            print(
                f"{'PRODUCT':<18}"
                f"{'QTY':<10}"
                f"{'PRICE':<12}"
                f"{'GST %':<10}"
                f"{'TAX':<12}"
                f"{'TOTAL':<12}"
            )

            print("-" * 90)

            for product_id, item in cart.items():

                line_subtotal = Billing.money(
                    item["quantity"] * item["price"]
                )

                line_gst = Billing.money(
                    line_subtotal * item["gst"] / Decimal("100")
                )

                line_total = Billing.money(
                    line_subtotal + line_gst
                )

                subtotal += line_subtotal
                total_gst += line_gst

                bill_items.append({
                    "product_id": product_id,
                    "product_name": item["product_name"],
                    "unit": item["unit"],
                    "quantity": item["quantity"],
                    "price": item["price"],
                    "gst": item["gst"],
                    "line_subtotal": line_subtotal,
                    "gst_amount": line_gst,
                    "line_total": line_total
                })

                print(
                    f"{item['product_name']:<18}"
                    f"{str(item['quantity']):<10}"
                    f"{str(item['price']):<12}"
                    f"{str(item['gst']):<10}"
                    f"{str(line_gst):<12}"
                    f"{str(line_total):<12}"
                )

            subtotal = Billing.money(subtotal)
            total_gst = Billing.money(total_gst)

            grand_total = Billing.money(
                subtotal + total_gst
            )

            print("-" * 90)

            print(f"Subtotal:     Rs. {subtotal}")
            print(f"GST Amount:   Rs. {total_gst}")
            print(f"Grand Total:  Rs. {grand_total}")

            # Step 4: Payment method
            print("\nPayment Methods:")
            print("1. Cash")
            print("2. UPI")
            print("3. Card")

            payment_choices = {
                "1": "Cash",
                "2": "UPI",
                "3": "Card"
            }

            payment_choice = input(
                "Select Payment Method: "
            ).strip()

            if payment_choice not in payment_choices:

                print("Invalid payment method. Billing cancelled.")
                return

            payment_method = payment_choices[payment_choice]

            confirm = input(
                "\nConfirm billing? (Y/N): "
            ).strip().upper()

            if confirm != "Y":

                print("Billing cancelled.")
                return

            # Step 5: Save invoice and update stock atomically
            invoice_no = Billing.generate_invoice_number()

            invoice_date = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            try:

                    with connection:

                        cursor.execute("""
                            INSERT INTO invoices (
                                invoice_no,
                                customer_id,
                                invoice_date,
                                subtotal,
                                gst_amount,
                                grand_total,
                                payment_method
                            )
                            VALUES (?, ?, ?, ?, ?, ?, ?)
                        """, (
                            invoice_no,
                            customer_id,
                            invoice_date,
                            float(subtotal),
                            float(total_gst),
                            float(grand_total),
                            payment_method
                        ))

                        invoice_id = cursor.lastrowid

                        for item in bill_items:

                            cursor.execute("""
                                INSERT INTO invoice_items (
                                    invoice_id,
                                    product_id,
                                    product_name,
                                    unit,
                                    quantity,
                                    unit_price,
                                    gst_percent,
                                    line_subtotal,
                                    gst_amount,
                                    line_total
                                )
                                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                            """, (
                                invoice_id,
                                item["product_id"],
                                item["product_name"],
                                item["unit"],
                                float(item["quantity"]),
                                float(item["price"]),
                                float(item["gst"]),
                                float(item["line_subtotal"]),
                                float(item["gst_amount"]),
                                float(item["line_total"])
                            ))

                            cursor.execute("""
                                UPDATE products

                                SET stock_qty = stock_qty - ?

                                WHERE product_id = ?
                                AND is_active = 1
                                AND stock_qty >= ?
                            """, (
                                float(item["quantity"]),
                                item["product_id"],
                                float(item["quantity"])
                            ))

                            if cursor.rowcount != 1:

                                raise ValueError(
                                    f"Insufficient stock for "
                                    f"{item['product_name']}."
                                )

                    # Step 6: Print final invoice
                    print("\n" + "=" * 45)
                    print("          DAIRY SHOP INVOICE")
                    print("=" * 45)

                    print("Invoice No :", invoice_no)
                    print("Date       :", invoice_date)
                    print("Customer   :", customer["customer_name"])
                    print("Phone      :", customer["phone"] or "-")

                    print("-" * 45)

                    for item in bill_items:

                        print(
                            f"{item['product_name']} "
                            f"({item['quantity']} {item['unit']})"
                        )

                        print(
                            f"  {item['quantity']} x "
                            f"Rs.{item['price']} = "
                            f"Rs.{item['line_subtotal']}"
                        )

                        print(
                            f"  GST: Rs.{item['gst_amount']} | "
                            f"Total: Rs.{item['line_total']}"
                        )

                    print("-" * 45)

                    print(f"Subtotal    : Rs. {subtotal}")
                    print(f"GST         : Rs. {total_gst}")
                    print(f"Grand Total : Rs. {grand_total}")

                    print("Payment     :", payment_method)

                    print("=" * 45)
                    print("       THANK YOU! VISIT AGAIN")
                    print("=" * 45)
                    
                    print("\nInvoice generated successfully!")
                    
            except sqlite3.IntegrityError as error:

                raise ValueError(
                    "Database integrity error: "
                    f"{error}"
                ) from error

        except (sqlite3.Error, ValueError) as error:

            print("\nBilling failed:", error)
            print("Any partial database changes were rolled back.")

        finally:

            connection.close()
