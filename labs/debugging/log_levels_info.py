import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

logging.debug("The value of count is 3.")
logging.info("The file was read.")
logging.warning("The file has no rows.")
logging.error("The file could not be read.")
logging.critical("The disk is full.")
