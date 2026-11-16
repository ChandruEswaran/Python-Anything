
import sqlite3

from database import get_connection


class Customer:

    @staticmethod
    def add_customer():

        print("\n========== ADD CUSTOMER ==========")

        name = input("Enter Customer Name: ").strip()

        if not name:
            print("Customer name cannot be empty!")
            return

        phone = input("Enter Phone Number: ").strip()

        if phone and not phone.isdigit():
            print("Phone number must contain digits only!")
            return

        if phone and len(phone) != 10:
            print("Phone number must contain 10 digits!")
            return

        address = input("Enter Address: ").strip()

        connection = get_connection()

        try:

            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO customers (
                    customer_name,
                    phone,
                    address
                )
                VALUES (?, ?, ?)
            """, (
                name,
                phone if phone else None,
                address
            ))

            connection.commit()

            print("\nCustomer registered successfully!")
            print("Customer ID:", cursor.lastrowid)

        except sqlite3.IntegrityError:

            print("\nThis phone number is already registered!")

        except sqlite3.Error as error:

            print("Database error:", error)

        finally:

            connection.close()

    @staticmethod
    def view_customers():

        print("\n========== CUSTOMER LIST ==========")

        connection = get_connection()

        try:

            cursor = connection.cursor()

            cursor.execute("""
                SELECT *
                FROM customers
                ORDER BY customer_id
            """)

            customers = cursor.fetchall()

            if not customers:
                print("No customers found!")
                return

            print(
                f"\n{'ID':<6}"
                f"{'NAME':<25}"
                f"{'PHONE':<15}"
                f"ADDRESS"
            )

            print("-" * 75)

            for customer in customers:

                print(
                    f"{customer['customer_id']:<6}"
                    f"{customer['customer_name']:<25}"
                    f"{customer['phone'] or '-':<15}"
                    f"{customer['address'] or '-'}"
                )

        except sqlite3.Error as error:

            print("Database error:", error)

        finally:

            connection.close()

    @staticmethod
    def search_customer(customer_id):

        connection = get_connection()

        try:

            cursor = connection.cursor()

            cursor.execute("""
                SELECT *
                FROM customers
                WHERE customer_id = ?
            """, (customer_id,))

            return cursor.fetchone()

        finally:

            connection.close()
