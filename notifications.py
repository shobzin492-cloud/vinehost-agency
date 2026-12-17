import logging
import os
import smtplib
import ssl
from email.message import EmailMessage

logger = logging.getLogger(__name__)


def send_admin_notification(enquiry_id):
    host = os.getenv("SMTP_HOST", "").strip()
    username = os.getenv("SMTP_USERNAME", "").strip()
    password = os.getenv("SMTP_PASSWORD", "")
    admin_email = os.getenv("ADMIN_EMAIL", "").strip()
    try:
        port = int(os.getenv("SMTP_PORT", "465"))
    except ValueError:
        logger.error("SMTP_PORT must be a number.")
        return False

    if not all([host, username, password, admin_email]):
        logger.warning("Email notification is not configured; enquiry remains stored.")
        return False
    if port not in (465, 587):
        logger.error("SMTP_PORT must be 465 (SSL) or 587 (STARTTLS).")
        return False

    email = EmailMessage()
    email["Subject"] = "New VineHostAgency Enquiry"
    email["From"] = username
    email["To"] = admin_email
    email.set_content(
        "VINEHOSTAGENCY\n\nA new website enquiry has been received.\n\n"
        f"Reference: {enquiry_id}\n\n"
        "The customer's information is stored in the encrypted enquiry database. "
        "Use your authorised enquiry management process to review it."
    )
    context = ssl.create_default_context()
    try:
        if port == 465:
            with smtplib.SMTP_SSL(host, port, context=context, timeout=20) as server:
                server.login(username, password)
                server.send_message(email)
        else:
            with smtplib.SMTP(host, port, timeout=20) as server:
                server.ehlo()
                server.starttls(context=context)
                server.ehlo()
                server.login(username, password)
                server.send_message(email)
        return True
    except (OSError, smtplib.SMTPException) as exc:
        logger.error("Could not send enquiry notification: %s", type(exc).__name__)
        return False
