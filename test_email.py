import os
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv()

SMTP_CONFIG = {
    'host':     os.getenv('SMTP_HOST',     'smtp.gmail.com'),
    'port':     int(os.getenv('SMTP_PORT', '587')),
    'user':     os.getenv('SMTP_USER',     ''),
    'password': os.getenv('SMTP_PASSWORD', '')
}

def test_send():
    print(f"Testing SMTP with user: {SMTP_CONFIG['user']}")
    if not SMTP_CONFIG['user'] or not SMTP_CONFIG['password']:
        print("❌ ERROR: SMTP_USER or SMTP_PASSWORD is empty in .env")
        return

    to_email = SMTP_CONFIG['user'] # Send to self
    subject = "TomatoGuard SMTP Test"
    message_body = "This is a test email from the TomatoGuard system."

    try:
        msg = MIMEMultipart()
        msg['From'] = SMTP_CONFIG['user']
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(message_body, 'plain'))

        print("Connecting to server...")
        server = smtplib.SMTP(SMTP_CONFIG['host'], SMTP_CONFIG['port'])
        server.set_debuglevel(1) # Show detailed logs
        print("Starting TLS...")
        server.starttls()
        print("Logging in...")
        server.login(SMTP_CONFIG['user'], SMTP_CONFIG['password'])
        print("Sending message...")
        server.send_message(msg)
        server.quit()
        print("✅ SUCCESS: Email sent successfully!")
    except Exception as e:
        print(f"❌ FAILED: {e}")

if __name__ == "__main__":
    test_send()
