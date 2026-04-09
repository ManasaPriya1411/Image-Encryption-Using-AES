import smtplib
import random
import time
from email.mime.text import MIMEText
from tkinter import messagebox

SMTP_EMAIL = "miniprojectaes@gmail.com"
APP_PASSWORD = "klik gpvl tadv muub"

# Store OTP with timestamp
otp_store = {}

OTP_EXPIRY = 120   # seconds


def send_otp(email, purpose="general"):

    otp = str(random.randint(100000, 999999))
    otp_store[email] = (otp, time.time())

    # 🔐 Custom message based on purpose
    if purpose == "encrypt":
        message_text = f"Your OTP for IMAGE ENCRYPTION is: {otp}\nThis OTP is valid for 120 seconds."
    elif purpose == "decrypt":
        message_text = f"Your OTP for IMAGE DECRYPTION is: {otp}\nThis OTP is valid for 120 seconds."
    else:
        message_text = f"Your OTP is: {otp}\nThis OTP is valid for 120 seconds."

    msg = MIMEText(message_text)
    msg['Subject'] = "OTP Verification"
    msg['From'] = SMTP_EMAIL
    msg['To'] = email

    try:
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(SMTP_EMAIL, APP_PASSWORD)
        server.send_message(msg)
        server.quit()

        return True

    except Exception as e:
        messagebox.showerror("Email Error", str(e))
        return False


def verify_otp(email, entered):

    if email not in otp_store:
        return False

    otp, timestamp = otp_store[email]

    # ⏳ Check expiry
    if time.time() - timestamp > OTP_EXPIRY:
        del otp_store[email]
        return False

    # ✅ Match OTP
    if otp == entered:
        del otp_store[email]   # remove after use
        return True

    return False