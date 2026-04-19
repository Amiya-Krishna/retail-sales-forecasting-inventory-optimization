import logging
import os

def setup_logger():

    # Ensure logs directory exists
    if not os.path.exists("logs"):
        os.makedirs("logs")

    logging.basicConfig(
        filename="logs/system.log",
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )

    return logging


def log_info(msg):
    logging.info(msg)
    print(msg)


def log_warning(msg):
    logging.warning(msg)
    print("⚠️ WARNING:", msg)


def log_error(msg, error=None):
    logging.error(msg)

    if error:
        logging.exception(error)  # full traceback

    print("❌ ERROR:", msg)