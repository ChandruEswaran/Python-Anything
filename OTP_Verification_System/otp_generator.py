
import secrets


def generate_otp():

    # Generate a secure six-digit OTP
    otp = str(secrets.randbelow(1000000)).zfill(6)

    return otp
