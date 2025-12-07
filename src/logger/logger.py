import logging

class Logger:
    def __init__(self):
        logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s:%(message)s')

    @staticmethod
    def info(message: str):
        logging.info(message)

    @staticmethod
    def warn(message: str):
        logging.warning(message)

    @staticmethod
    def error(message: str):
        logging.error(message)


