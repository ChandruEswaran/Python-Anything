# OTP Verification System

A lightweight email verification flow: enter an email address, receive a one-time code, and verify it before it expires.

## What it can do

- Check email address format
- Send a six-digit OTP by Gmail
- Allow OTP verification and resend
- Expire codes and limit repeated attempts

## Setup and run

From this folder, install the email configuration dependency:

```bash
python -m pip install python-dotenv
```

Add these values to a local `.env` file in this folder:

```dotenv
SENDER_EMAIL=your-address@gmail.com
SENDER_PASSWORD=your-google-app-password
```

Then run:

```bash
python main.py
```

Use a Google App Password (typically with 2-Step Verification enabled), not your normal account password. Never commit `.env` or share its contents. Email delivery requires an internet connection.
