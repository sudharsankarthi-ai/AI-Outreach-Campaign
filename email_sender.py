import smtplib
from email.message import EmailMessage

from config import (
    EMAIL_ADDRESS,
    EMAIL_PASSWORD,
    SMTP_SERVER,
    SMTP_PORT,
    DRY_RUN
)

from logger import logger


def send_email(recipient, subject, body):

    if DRY_RUN:

        logger.info(f"[DRY RUN] Email would be sent to {recipient}")

        print("\n📨 DRY RUN MODE")
        print(f"Recipient : {recipient}")
        print("Status    : Email NOT actually sent.\n")

        return

    msg = EmailMessage()

    msg["From"] = EMAIL_ADDRESS
    msg["To"] = recipient
    msg["Subject"] = subject

    msg.set_content(body)

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as smtp:

        smtp.starttls()

        smtp.login(
            EMAIL_ADDRESS,
            EMAIL_PASSWORD
        )

        smtp.send_message(msg)

    logger.info(f"Email sent to {recipient}")