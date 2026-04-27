import sqlite3
from config import DB_PATH

def load_data(df):
    try:
        conn = sqlite3.connect(DB_PATH)

        df.to_sql("sales", conn, if_exists="replace", index=False)

        conn.close()

    except Exception as e:
        raise Exception(f"Loading failed: {e}")