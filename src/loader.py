import pandas as pd
import logging

def load_customers(file_path):
    try:
        return pd.read_csv(file_path)
    except Exception as e:
        logging.error(f"Failed to load customers file: {e}")
        return pd.DataFrame()

def load_orders(file_path):
    try:
        return pd.read_csv(file_path)
    except Exception as e:
        logging.error(f"Failed to load orders file: {e}")
        return pd.DataFrame()