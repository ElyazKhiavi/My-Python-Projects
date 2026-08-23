# main.py
# --------
# Sales Data CSV Analyzer
# Reads a CSV, filters high-value orders, calculates statistics,
# and exports the filtered data to a new CSV.

import pandas as pd

# Constant for the output file name
OUTPUT_FILE_NAME = "filtered_sales.csv"

# Input file name
INPUT_FILE_NAME = "sales_data.csv"


def main():
    """Main function: load, filter, analyze, and export sales data."""
    # 1. Read the CSV into a pandas DataFrame
    data = pd.read_csv(INPUT_FILE_NAME)

    # 2. Print the first 5 rows of the original data
    print("--- Original Data ---")
    print(data.head(5))

    # 3. Filter the entire DataFrame for orders with Sales > 500
    high_value_orders = data[data["Sales"] > 500]

    # 4. Print the filtered DataFrame
    print("\n--- High Value Orders (Sales > $500) ---")
    print(high_value_orders)

    # 5. Calculate and print total and average sales from the filtered data
    total_sales = high_value_orders["Sales"].sum()
    average_sale = high_value_orders["Sales"].mean()
    print(f"Total High-Value Sales: ${total_sales:.2f}")
    print(f"Average High-Value Sale: ${average_sale:.2f}")

    # 6. Export the filtered DataFrame to a CSV file without the index
    high_value_orders.to_csv(OUTPUT_FILE_NAME, index=False)
    print(f"\nFiltered data exported to '{OUTPUT_FILE_NAME}'.")


if __name__ == "__main__":
    main()