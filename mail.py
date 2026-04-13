
import smtplib
import os
from dotenv import load_dotenv
import sqlite3
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# RESET DATABASE BEFORE NEW SIMULATION
conn = sqlite3.connect("phishing.db")
cursor = conn.cursor()

cursor.execute("DELETE FROM user_activity")

conn.commit()
conn.close()

print("Old simulation data cleared.")
# ===============================
# CONFIGURATION
# ===============================

load_dotenv()

sender_email = os.getenv("EMAIL")
app_password = os.getenv("APP_PASSWORD")

# Update this every time ngrok restarts
base_url = "https://christinia-septilateral-ellamae.ngrok-free.dev/login"

users = [
    {"email": "gamil1@gmail.com", "uid": "U001"},
    {"email": "gmail2@gmail.com", "uid": "U002"},
    {"email": "gamil3@gmail.com", "uid": "U003"},
]
# ===============================
# LOG EMAIL SENT
# ===============================
def log_email_sent(uid):
    conn = sqlite3.connect("phishing.db")
    cursor = conn.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO user_activity (user_id, action_type, timestamp)
        VALUES (?, ?, ?)
    """, (uid, "email_sent", timestamp))

    conn.commit()
    conn.close()

# ===============================
# SEND EMAIL FUNCTION
# ===============================
def send_email(receiver_email, uid):
    link = f"{base_url}?uid={uid}"

    subject = "Urgent: Account Verification Required"

    body = f"""
Dear Customer,

We detected unusual activity on your SecureTrust Bank account.

To prevent account suspension, please verify immediately using the link below:

https://christinia-septilateral-ellamae.ngrok-free.dev/login?uid=U001

Failure to verify within 24 hours may result in temporary suspension.

Security Team
SecureTrust Bank
"""
    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.quit()

        log_email_sent(uid)

        print(f"[SUCCESS] Sent to {receiver_email} | UID: {uid}")

    except Exception as e:
        print(f"[ERROR] Failed for {receiver_email}: {e}")


# ===============================
# MAIN LOOP
# ===============================
for user in users:
    send_email(user["email"], user["uid"])