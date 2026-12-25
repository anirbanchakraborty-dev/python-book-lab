import logging

try:
    print(10 / 0)
except ZeroDivisionError:
    logging.exception("The share could not be worked out.")
print("The program goes on.")
