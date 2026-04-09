import smtplib, random, time
from email.mime.text import MIMEText

SMTP_EMAIL = "YOURMAIL@gmail.com"
APP_PASSWORD = "APP_PASSWORD_HERE"

otp_store = {}
OTP_EXPIRY = 60   # seconds


def send_otp(email):
    otp = str(random.randint(100000, 999999))
    otp_store[email] = (otp, time.time())

    msg = MIMEText(f"Your Secure Image Vault OTP is: {otp}\nValid for 60 seconds")
    msg['Subject'] = 'Image Vault OTP'
    msg['From'] = SMTP_EMAIL
    msg['To'] = email

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(SMTP_EMAIL, APP_PASSWORD)
            server.send_message(msg)

        return True

    except Exception as e:
        print("Email Error:", e)
        return False


def verify_otp(email, user_otp):

    if email not in otp_store:
        return False

    otp, timestamp = otp_store[email]

    # ⏳ expiry check
    if time.time() - timestamp > OTP_EXPIRY:
        del otp_store[email]
        return False

    # ✅ match check
    if user_otp == otp:
        del otp_store[email]
        return True

    return False