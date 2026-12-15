import os
import resend

from backend.core.config import CONTACT_RECEIVER_EMAIL


def send_contact_email(
    name: str,
    sender_email: str,
    subject: str,
    message: str
):

    api_key = os.getenv("RESEND_API_KEY")

    if not api_key:
        raise ValueError("Resend API key is not configured.")

    resend.api_key = api_key

    email = {
        "from": "JUICE PORTFOLIO <onboarding@resend.dev>",
        "to": [CONTACT_RECEIVER_EMAIL],
        "reply_to": sender_email,
        "subject": f"Portfolio Contact: {subject}",
        "text": f"""
New message from your portfolio.

Name: {name}
Email: {sender_email}
Subject: {subject}

Message:
{message}
"""
    }

    response = resend.Emails.send(email)

    return response
