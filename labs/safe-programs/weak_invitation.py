"""Exercise: makes an invitation link and logs what it did. What is weak?"""

import logging
import random
import sys

MAIL_PASSWORD = "an-invented-password"

logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(message)s")


def invite(name):
    number = random.randrange(1000, 10_000)
    link = f"/join?guest={name}&ticket={number}"
    logging.info("sent %s with the password %s", name, MAIL_PASSWORD)
    return link


random.seed(7)  # fixed, so that the page does not change
print(invite("Anna"))
print("tickets to try before one must be right:", 10_000 - 1000)
