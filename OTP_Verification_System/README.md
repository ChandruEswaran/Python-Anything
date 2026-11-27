# OTP Verification System

A lightweight email verification flow: enter an email address, receive a one-time code, and verify it before it expires. Develop a working Real-time Email OTP Verification System with OTP generation, email delivery, expiration time, verification attempts and resend functionality.

An OTP (One-Time Password) is a temporary verification code used to confirm a user's identity. For example, when a user enters their email address, the application generates a six-digit OTP and sends it to that email address.

The user must enter the correct OTP within the specified time to complete verification.

## Implement the following features
| Functionality | Description |
|---|---|
| Email input | `Accept user email address` |
| OTP generation | `Generate random six-digit OTP` |
| Email delivery | `Send OTP through SMTP` |
| OTP verification | `Validate entered OTP` |
| Expiration | `OTP valid for 2 minutes` |
| Resend OTP | `Generate and send a new OTP` |
| Attempt limit | `Maximum 3 incorrect attempts per OTP` |
| Email validation | `Validate email format` |
| Verification status | `Display success or failure` |

### Understand the OTP Workflow

| OTP Verification Steps | Details |
| :--- | :--- |
| **Step 1: User enters email address** | Example: `user@example.com` |
| ⬇️ | |
| **Step 2: Generate 6-digit OTP** | **`*82*3*`** *(Illustrative OTP only)* |
| ⬇️ | |
| **Step 3: Send OTP through email** | ✉️ |
| ⬇️ | |
| **Step 4: User enters received OTP** | `4**2*1` |
| ⬇️ | |

| ✅ Correct OTP | ❌ Incorrect OTP |
| :--- | :--- |
| **Verification successful** | **Retry or resend** |

## Email SMTP configuration

For this project, we'll use Gmail SMTP.

<div>
  <a href="mailto:your.email@gmail.com">
    <img src="https://cdn.simpleicons.org/gmail/EA4335" width="32" height="32" alt="Gmail" />
  </a>
  <p>
    <strong>Gmail SMTP</strong> &rarr; Email delivery service<br>
    <code>SMTP server: smtp.gmail.com</code><br>
    <code>Port: 587 (STARTTLS)</code>
  </p>
</div>

> Important Gmail requirement: You should use a Google App Password, not your regular Gmail password.

To generate one:
1. Open your Google Account.
2. Enable 2-Step Verification.
3. Open Google Account App Passwords.
4. Generate an App Password.
5. Use that password in your .env file.

### What it can do

- Check email address format
- Send a six-digit OTP by Gmail
- Allow OTP verification and resend
- Expire codes and limit repeated attempts

Python class called OTPVerification to manage the complete OTP lifecycle.

Rules:

 Configuration | Value 
---|---
 OTP length | 6 digits
 OTP validity | 120 Seconds
 Maximum incorrect attempts | 3
 Maximum resends | 3
 Resend cooldown | 30 Seconds

### Explanation:
1. Accepts an email address.
2. Validates the email format.
3. Creates an OTPVerification object.
4. Sends the initial OTP.
5. Displays verification options.
6. Accepts OTP input.
7. Checks whether the OTP is correct or expired.
8. Allows OTP resend.
9. Displays verification success or failure.

### Execute the application

```
==================================================
        PYTHON OTP VERIFICATION SYSTEM
==================================================

Enter Your Email Address: user@gmail.com

Email format is valid!

OTP sent successfully!
Email: user@gmail.com
OTP validity: 2 minutes

==================================================
             OTP VERIFICATION
==================================================
1. Verify OTP
2. Resend OTP
3. Exit
==================================================
Enter Your Choice (1-3):
```

### Sample application outputs

1. Successful verification
```
Enter Your Email Address: user@gmail.com

Email format is valid!

OTP sent successfully!
Email: user@gmail.com
OTP validity: 2 minutes

Enter Your Choice (1-3): 1

OTP expires in 105 seconds.

Enter 6-Digit OTP: 482731

Email verification successful!

==================================================
       VERIFICATION COMPLETED
==================================================
Email: user@gmail.com
Status: VERIFIED
==================================================
```

Incorrect OTP

```
Enter Your Choice (1-3): 1

Enter 6-Digit OTP: 123456

Incorrect OTP!
Remaining attempts: 2
```

Second incorrect attempt:

```
Incorrect OTP!
Remaining attempts: 1
```

Third incorrect attempt:

```
Incorrect OTP!

Maximum attempts reached!
OTP verification has been locked.
```

#### OTP expired

```
Enter Your Choice (1-3): 1

Enter 6-Digit OTP: 482731

OTP has expired!
Please request a new OTP.
```

#### Resend OTP

```
Enter Your Choice (1-3): 2

OTP sent successfully!
Email: user@gmail.com
OTP validity: 2 minutes
```
> Please wait 25 seconds before requesting another OTP.

#### Invalid email

```
Enter Your Email Address: chandru@gmail

Invalid email address!
```
## Sample OTP Email

>
> **From:** `your_email@gmail.com`  
> **Subject:** Email OTP Verification
>
> Hello,
>
> Your One-Time Password (OTP) for email verification is:
>
> ### **`482731`**  
> <sub>*Illustrative OTP – actual code is randomly generated.*</sub>
>
> This OTP is valid for 2 minutes.
>
> Please do not share this OTP with anyone.
>
> If you did not request this verification, please ignore this email.
>
> Regards,  
> Python OTP Verification System

### Setup and run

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
