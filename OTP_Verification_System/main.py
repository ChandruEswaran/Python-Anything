
from validation import validate_email

from otp_verification import OTPVerification


def main():

    print("\n")
    print("=" * 50)
    print("          PYTHON OTP VERIFICATION SYSTEM")
    print("=" * 50)

    # Get email address
    email = input(
        "\nEnter Your Email Address: "
    ).strip()

    # Validate email
    if not validate_email(email):

        print("\nInvalid email address!")

        return

    print("\nEmail format is valid!")

    # Create OTP verification object
    verification = OTPVerification(email)

    # Send initial OTP
    sent = verification.send_new_otp()

    if not sent:

        print("Unable to start verification.")
        return

    # Verification menu
    while True:

        print("\n")
        print("=" * 50)
        print("              OTP VERIFICATION")
        print("=" * 50)

        print("1. Verify OTP")
        print("2. Resend OTP")
        print("3. Exit")

        print("=" * 50)

        choice = input(
            "Enter Your Choice (1-3): "
        ).strip()

        if choice == "1":

            remaining = verification.get_remaining_time()

            if remaining > 0:

                print(
                    f"\nOTP expires in {remaining} seconds."
                )

            entered_otp = input(
                "Enter 6-Digit OTP: "
            ).strip()

            success = verification.verify_otp(
                entered_otp
            )

            if success:

                print("\n" + "=" * 50)
                print("       VERIFICATION COMPLETED")
                print("=" * 50)

                print("Email:", email)
                print("Status: VERIFIED")

                print("=" * 50)

                break

            if verification.locked:

                print(
                    "\nPlease restart the application "
                    "to begin a new verification session."
                )

                break

        elif choice == "2":

            verification.send_new_otp(
                is_resend=True
            )

        elif choice == "3":

            print("\nVerification cancelled by user.")
            break

        else:

            print("\nInvalid choice! Select 1, 2 or 3.")


if __name__ == "__main__":

    main()
