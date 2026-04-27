import logging
import os

from scripts.extract import extract_data
from scripts.transform import transform_data
from scripts.load import load_data
from scripts.report import generate_reports
from config import LOG_PATH


def setup_logging():
    # Ensure log directory exists
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)

    logging.basicConfig(
        filename=LOG_PATH,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def run_pipeline():
    try:
        logging.info("ETL Pipeline Started")

        # Extract
        orders, customers, products = extract_data()
        logging.info("Data extracted successfully")

        # Transform
        df = transform_data(orders, customers, products)
        logging.info("Data transformed successfully")

        # Load
        load_data(df)
        logging.info("Data loaded into database successfully")

        # Report
        generate_reports(df)
        logging.info("Reports generated successfully")

        logging.info("ETL Pipeline Completed Successfully")

    except Exception as e:
        logging.error(f"Pipeline failed: {e}")
        raise  # re-raise for visibility


if __name__ == "__main__":
    setup_logging()
    run_pipeline()