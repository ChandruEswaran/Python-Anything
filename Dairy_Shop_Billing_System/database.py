
import sqlite3
import os


DATABASE_FOLDER = "database"
DATABASE_NAME = os.path.join(
    DATABASE_FOLDER,
    "dairy_shop.db"
)


def get_connection():

    os.makedirs(DATABASE_FOLDER, exist_ok=True)

    connection = sqlite3.connect(DATABASE_NAME)

    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():

    connection = get_connection()

    try:

        cursor = connection.cursor()

        # Customers table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (

                customer_id INTEGER PRIMARY KEY AUTOINCREMENT,

                customer_name TEXT NOT NULL,

                phone TEXT UNIQUE,

                address TEXT,

                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Products table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (

                product_id INTEGER PRIMARY KEY AUTOINCREMENT,

                product_name TEXT NOT NULL UNIQUE,

                category TEXT,

                unit TEXT NOT NULL,

                price REAL NOT NULL CHECK(price >= 0),

                stock_qty REAL NOT NULL DEFAULT 0
                    CHECK(stock_qty >= 0),

                gst_percent REAL NOT NULL DEFAULT 0
                    CHECK(gst_percent >= 0),

                is_active INTEGER NOT NULL DEFAULT 1,

                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Invoices table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS invoices (

                invoice_id INTEGER PRIMARY KEY AUTOINCREMENT,

                invoice_no TEXT NOT NULL UNIQUE,

                customer_id INTEGER NOT NULL,

                invoice_date TEXT NOT NULL,

                subtotal REAL NOT NULL,

                gst_amount REAL NOT NULL,

                grand_total REAL NOT NULL,

                payment_method TEXT NOT NULL,

                FOREIGN KEY(customer_id)
                    REFERENCES customers(customer_id)
            )
        """)

        # Invoice items table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS invoice_items (

                item_id INTEGER PRIMARY KEY AUTOINCREMENT,

                invoice_id INTEGER NOT NULL,

                product_id INTEGER NOT NULL,

                product_name TEXT NOT NULL,

                unit TEXT NOT NULL,

                quantity REAL NOT NULL,

                unit_price REAL NOT NULL,

                gst_percent REAL NOT NULL,

                line_subtotal REAL NOT NULL,

                gst_amount REAL NOT NULL,

                line_total REAL NOT NULL,

                FOREIGN KEY(invoice_id)
                    REFERENCES invoices(invoice_id),

                FOREIGN KEY(product_id)
                    REFERENCES products(product_id)
            )
        """)

        connection.commit()

        print("Database initialized successfully.")

    except sqlite3.Error:

        connection.rollback()

        raise

    finally:

        connection.close()
