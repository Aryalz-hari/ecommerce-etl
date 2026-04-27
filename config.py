import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(BASE_DIR, "database", "ecommerce.db")
LOG_PATH = os.path.join(BASE_DIR, "logs", "etl.log")