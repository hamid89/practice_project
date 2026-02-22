#!/usr/bin/env python3
from src import functions as f
import os
def main():
    path = input("Enter the path to the TSV file: ")
    if not os.path.isfile(path):
        print("File not found. Please check the path and try again.")
        return
    df = f.read_tsv(path)
    cleaned_df = f.cleaning_data(df)
    summary_stats = f.analyze_data(cleaned_df)
    print("Summary Statistics:")
    for key, value in summary_stats.items():
        print(f"{key}: {value}")
if __name__ == "__main__":
    main()