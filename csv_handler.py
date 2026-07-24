import pandas as pd


def load_leads(file_path):
    """
    Reads the CSV file and returns a DataFrame.
    """
    return pd.read_csv(file_path)