
from database import initialize_database
from customer import Customer
from product import Product
from billing import Billing
from reports import Reports


def main():

    initialize_database()

    while True:

        print("\n")
        print("=" * 55)
        print("       DAIRY SHOP BILLING MANAGEMENT SYSTEM")
        print("=" * 55)

        print("1. Add Customer")
        print("2. View Customers")
        print("3. Add Product")
        print("4. View Products")
        print("5. Update Product Price and Stock")
        print("6. Create Customer Bill")
        print("7. Daily Sales Report")
        print("8. Invoice History")
        print("9. Low Stock Report")
        print("10. Exit")

        print("=" * 55)

        choice = input("Enter Your Choice (1-10): ").strip()

        if choice == "1":

            Customer.add_customer()

        elif choice == "2":

            Customer.view_customers()

        elif choice == "3":

            Product.add_product()

        elif choice == "4":

            Product.view_products()

        elif choice == "5":

            Product.update_product()

        elif choice == "6":

            Billing.create_bill()

        elif choice == "7":

            Reports.daily_sales()

        elif choice == "8":

            Reports.invoice_history()

        elif choice == "9":

            Reports.low_stock_report()

        elif choice == "10":

            print("\nThank you for using Dairy Shop Billing System!")
            print("Application closed successfully.")

            break

        else:

            print("\nInvalid choice! Please select between 1 and 10.")


if __name__ == "__main__":

    main()
