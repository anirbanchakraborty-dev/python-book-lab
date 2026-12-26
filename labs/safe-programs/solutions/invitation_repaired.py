"""Takes the ticket from secrets, and keeps the password out of code and log."""

import logging
import secrets
import sys

logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(message)s")


def mail_password(settings):
    """Read the password. A real program passes os.environ here."""
    password = settings.get("MAIL_PASSWORD", "")
    if not password:
        raise SystemExit("set MAIL_PASSWORD before starting this program")
    return password


def invite(name, password):
    ticket = secrets.token_urlsafe(16)
    # The password would go to the mail server here, and nowhere else.
    logging.info("sent an invitation to %s", name)
    return f"/join?guest={name}&ticket={ticket}"


password = mail_password({"MAIL_PASSWORD": "an-invented-password"})
link = invite("Anna", password)
address, ticket = link.rsplit("=", 1)
print(f"{address}=...")
print("characters in the ticket:", len(ticket))
print("possible tickets:", f"2 to the power {16 * 8}")
print("two invitations are the same:", link == invite("Anna", password))
