
import sqlite3

from decimal import Decimal, InvalidOperation

from database import get_connection


class Product:

    @staticmethod
    def add_product():

        print("\n========== ADD PRODUCT ==========")

        name = input("Enter Product Name: ").strip()

        if not name:
            print("Product name cannot be empty!")
            return

        category = input("Enter Category: ").strip()

        unit = input(
            "Enter Unit (Litre/Kg/Packet/Piece): "
        ).strip()

        if not unit:
            print("Unit cannot be empty!")
            return

        try:

            price = Decimal(
                input("Enter Product Price: ").strip()
            )

            stock = Decimal(
                input("Enter Available Stock: ").strip()
            )

            gst = Decimal(
                input("Enter GST Percentage: ").strip()
            )

            if not all(value.is_finite() for value in (
                price, stock, gst
            )):
                raise ValueError("Invalid numeric value.")

            if price < 0 or stock < 0 or gst < 0:
                print("Price, stock and GST cannot be negative!")
                return

        except (InvalidOperation, ValueError):

            print("Please enter valid numeric values!")
            return

        connection = get_connection()

        try:

            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO products (
                    product_name,
                    category,
                    unit,
                    price,
                    stock_qty,
                    gst_percent
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                name,
                category,
                unit,
                float(price),
                float(stock),
                float(gst)
            ))

            connection.commit()

            print("\nProduct added successfully!")

        except sqlite3.IntegrityError:

            print("Product already exists!")

        except sqlite3.Error as error:

            print("Database error:", error)

        finally:

            connection.close()

    @staticmethod
    def view_products():

        print("\n========== PRODUCT LIST ==========")

        connection = get_connection()

        try:

            cursor = connection.cursor()

            cursor.execute("""
                SELECT *
                FROM products
                WHERE is_active = 1
                ORDER BY product_id
            """)

            products = cursor.fetchall()

            if not products:
                print("No products found!")
                return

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

        except sqlite3.Error as error:

            print("Database error:", error)

        finally:

            connection.close()

    @staticmethod
    def update_product():

        print("\n========== UPDATE PRODUCT ==========")

        try:

            product_id = int(
                input("Enter Product ID: ")
            )

            new_price = Decimal(
                input("Enter New Price: ")
            )

            new_stock = Decimal(
                input("Enter New Stock Quantity: ")
            )

            if not all(value.is_finite() for value in (
                new_price, new_stock
            )):
                raise ValueError("Invalid numeric value.")

            if new_price < 0 or new_stock < 0:
                print("Price and stock cannot be negative!")
                return

        except (ValueError, InvalidOperation):

            print("Invalid input!")
            return

        connection = get_connection()

        try:

            cursor = connection.cursor()

            cursor.execute("""
                UPDATE products

                SET price = ?,
                    stock_qty = ?

                WHERE product_id = ?
                  AND is_active = 1
            """, (
                float(new_price),
                float(new_stock),
                product_id
            ))

            connection.commit()

            if cursor.rowcount == 0:
                print("Product not found!")
            else:
                print("Product updated successfully!")

        except sqlite3.Error as error:

            print("Database error:", error)

        finally:

            connection.close()
