
from database import get_connection

class Reports:

    @staticmethod
    def daily_sales():

        print("\n========== DAILY SALES REPORT ==========")

        report_date = input(
            "Enter Date (YYYY-MM-DD) or press Enter for Today: "
        ).strip()

        if not report_date:

            from datetime import date

            report_date = date.today().isoformat()

        connection = get_connection()

        try:

            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    COUNT(*) AS total_bills,
                    COALESCE(SUM(subtotal), 0) AS subtotal,
                    COALESCE(SUM(gst_amount), 0) AS gst_amount,
                    COALESCE(SUM(grand_total), 0) AS total_sales

                FROM invoices

                WHERE DATE(invoice_date) = ?
            """, (report_date,))

            result = cursor.fetchone()

            print("\nReport Date :", report_date)
            print("Total Bills :", result["total_bills"])
            print("Subtotal    : Rs.", f"{result['subtotal']:.2f}")
            print("GST Amount  : Rs.", f"{result['gst_amount']:.2f}")
            print("Total Sales : Rs.", f"{result['total_sales']:.2f}")

        except Exception as error:

            print("Report error:", error)

        finally:

            connection.close()

    @staticmethod
    def invoice_history():

        print("\n========== INVOICE HISTORY ==========")

        connection = get_connection()

        try:

            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    i.invoice_no,
                    i.invoice_date,
                    c.customer_name,
                    i.grand_total,
                    i.payment_method

                FROM invoices i

                JOIN customers c
                    ON i.customer_id = c.customer_id

                ORDER BY i.invoice_id DESC
            """)

            invoices = cursor.fetchall()

            if not invoices:

                print("No invoices found!")
                return

            print(
                f"\n{'INVOICE NO':<30}"
                f"{'DATE':<22}"
                f"{'CUSTOMER':<20}"
                f"{'TOTAL':<12}"
                f"PAYMENT"
            )

            print("-" * 105)

            for invoice in invoices:

                print(
                    f"{invoice['invoice_no']:<30}"
                    f"{invoice['invoice_date']:<22}"
                    f"{invoice['customer_name']:<20}"
                    f"{invoice['grand_total']:<12.2f}"
                    f"{invoice['payment_method']}"
                )

        except Exception as error:

            print("Report error:", error)

        finally:

            connection.close()

    @staticmethod
    def low_stock_report():

        print("\n========== LOW STOCK REPORT ==========")

        try:

            threshold = float(
                input("Enter Low Stock Threshold: ")
            )

            if not 0 <= threshold < float("inf"):
                raise ValueError()

        except ValueError:

            print("Enter a valid non-negative threshold!")
            return

        connection = get_connection()

        try:

            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    product_id,
                    product_name,
                    unit,
                    stock_qty

                FROM products

                WHERE stock_qty <= ?
                  AND is_active = 1

                ORDER BY stock_qty
            """, (threshold,))

            products = cursor.fetchall()

            if not products:

                print("No low-stock products found!")
                return

            print(
                f"\n{'ID':<6}"
                f"{'PRODUCT':<25}"
                f"{'STOCK':<15}"
                f"UNIT"
            )

            print("-" * 60)

            for product in products:

                print(
                    f"{product['product_id']:<6}"
                    f"{product['product_name']:<25}"
                    f"{product['stock_qty']:<15.2f}"
                    f"{product['unit']}"
                )

        except Exception as error:

            print("Report error:", error)

        finally:

            connection.close()
