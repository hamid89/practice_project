import pandas as pd
import numpy as np

def read_tsv(file_path):
    """
    Reads a TSV file and returns a pandas DataFrame.
    
    Parameters:
    file_path (str): The path to the TSV file.
    
    Returns:
    pd.DataFrame: A DataFrame containing the data from the TSV file.
    """
    return pd.read_csv(file_path, sep='\t')
def cleaning_data(df):
    """
    Cleans the DataFrame by handling missing values and converting data types.
    
    Parameters:
    df (pd.DataFrame): The DataFrame to be cleaned.
    
    Returns:
    pd.DataFrame: A cleaned DataFrame.
    """
    # Fill missing values with the mean of the column
    df.fillna(df.mean(), inplace=True)
    
    # Convert data types if necessary (example: convert 'date' column to datetime)
    if 'date' in df.columns:
        df['date'] = pd.to_datetime(df['date'], errors='coerce')
    
    return df
def analyze_data(df):
    """
    Analyzes the DataFrame and returns summary statistics.
    
    Parameters:
    df (pd.DataFrame): The DataFrame to be analyzed.
    
    Returns:
    dict: A dictionary containing summary statistics of the DataFrame.
    """
    summary = {
        'mean': df.mean(),
        'median': df.median(),
        'std': df.std(),
        'min': df.min(),
        'max': df.max()
    }
    return summary