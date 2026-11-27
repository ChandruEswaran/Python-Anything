
import os
import smtplib
import ssl

from email.message import EmailMessage
from dotenv import load_dotenv


# Load credentials
load_dotenv()

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465

SENDER_EMAIL = os.getenv("SENDER_EMAIL", "").strip()

SENDER_PASSWORD = os.getenv(
    "SENDER_PASSWORD", ""
).replace(" ", "").strip()


def send_otp_email(receiver_email, otp):

    if not SENDER_EMAIL or not SENDER_PASSWORD:
        raise RuntimeError(
            "Email credentials are missing in .env file!"
        )

    message = EmailMessage()

    message["Subject"] = "Email OTP Verification"
    message["From"] = SENDER_EMAIL
    message["To"] = receiver_email

    message.set_content(f"""
Hello,

Your One-Time Password (OTP) for email verification is:

{otp}

This OTP is valid for 2 minutes.

Please do not share this OTP with anyone.

If you did not request this verification, please ignore this email.

Regards,
Python OTP Verification System
""")

    stage = "SMTP connection"

    try:

        context = ssl.create_default_context()

        with smtplib.SMTP_SSL(
            SMTP_SERVER,
            SMTP_PORT,
            timeout=30,
            context=context
        ) as server:

            stage = "Gmail EHLO handshake"
            server.ehlo()

            print("SMTP connection successful.")

            stage = "Gmail authentication"

            server.login(
                SENDER_EMAIL,
                SENDER_PASSWORD
            )

            print("Gmail authentication successful.")

            stage = "Email delivery"

            server.send_message(message)

            print("OTP email delivered successfully.")

        return True

    except smtplib.SMTPAuthenticationError as error:

        raise RuntimeError(
            f"Gmail authentication failed: {error}"
        )

    except smtplib.SMTPServerDisconnected as error:

        raise RuntimeError(
            f"Gmail disconnected during {stage}: {error}"
        )

    except (smtplib.SMTPException, OSError, TimeoutError) as error:

        raise RuntimeError(
            f"Failure during {stage}: {error}"
        )