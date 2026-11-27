
import time
import hmac
import hashlib
import secrets

from otp_generator import generate_otp
from email_service import send_otp_email


class OTPVerification:

    def __init__(self, email):

        self.email = email

        self.otp_hash = None

        self.expiry_time = None

        self.attempts = 0

        self.max_attempts = 3

        self.validity_seconds = 120

        self.resend_count = 0

        self.max_resends = 3

        self.resend_cooldown = 30

        self.last_sent_time = None

        self.verified = False

        self.locked = False

    def _hash_otp(self, otp):

        return hashlib.sha256(
            otp.encode("utf-8")
        ).hexdigest()

    def _clear_otp(self):

        self.otp_hash = None
        self.expiry_time = None

    def send_new_otp(self, is_resend=False):

        if self.verified:

            print("Email is already verified!")
            return False

        if self.locked:

            print("OTP verification is locked!")
            return False

        current_time = time.monotonic()

        if is_resend:

            if self.resend_count >= self.max_resends:

                print("Maximum OTP resend limit reached!")
                return False

            if self.last_sent_time is not None:

                elapsed = (
                    current_time - self.last_sent_time
                )

                if elapsed < self.resend_cooldown:

                    remaining = int(
                        self.resend_cooldown - elapsed
                    ) + 1

                    print(
                        f"Please wait {remaining} seconds "
                        "before requesting another OTP."
                    )

                    return False

        otp = generate_otp()

        try:

            send_otp_email(
                self.email,
                otp
            )

        except Exception as error:

            print("\nUnable to send OTP email.")
            print("Error:", error)

            return False

        # Store only the OTP hash
        self.otp_hash = self._hash_otp(otp)

        # Start expiration timer after successful delivery
        self.expiry_time = (
            time.monotonic() + self.validity_seconds
        )

        self.attempts = 0

        self.last_sent_time = time.monotonic()

        if is_resend:

            self.resend_count += 1

        print("\nOTP sent successfully!")
        print("Email:", self.email)
        print("OTP validity: 2 minutes")

        return True

    def verify_otp(self, entered_otp):

        if self.verified:

            print("Email is already verified!")
            return True

        if self.locked:

            print("Verification locked due to failed attempts!")
            return False

        if self.otp_hash is None:

            print("No active OTP. Please request a new OTP.")
            return False

        if time.monotonic() >= self.expiry_time:

            self._clear_otp()

            print("OTP has expired!")
            print("Please request a new OTP.")

            return False

        if (
            len(entered_otp) != 6
            or not entered_otp.isdigit()
        ):

            self.attempts += 1

            print("OTP must contain exactly 6 digits!")

            self._check_attempt_limit()

            return False

        entered_hash = self._hash_otp(
            entered_otp
        )

        if hmac.compare_digest(
            self.otp_hash,
            entered_hash
        ):

            self.verified = True

            self._clear_otp()

            print("\nEmail verification successful!")

            return True

        else:

            self.attempts += 1

            remaining = (
                self.max_attempts - self.attempts
            )

            print("\nIncorrect OTP!")

            if remaining > 0:

                print(
                    f"Remaining attempts: {remaining}"
                )

            self._check_attempt_limit()

            return False

    def _check_attempt_limit(self):

        if self.attempts >= self.max_attempts:

            self.locked = True

            self._clear_otp()

            print("\nMaximum attempts reached!")
            print("OTP verification has been locked.")

    def get_remaining_time(self):

        if self.expiry_time is None:

            return 0

        remaining = (
            self.expiry_time - time.monotonic()
        )

        return max(0, int(remaining))
