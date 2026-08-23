# Sales Data CSV Analyzer

> ⏱️ **Time Spent Coding:** `~30m`

## Core Concepts
- **Pandas DataFrames**: Loading CSV data into a DataFrame for in-memory manipulation and analysis.
- **Boolean Indexing (Filtering)**: Using conditions like `df["Sales"] > 500` to filter rows in a DataFrame.
- **Data Aggregation**: Calculating statistics on DataFrame columns using built-in methods like `.sum()` and `.mean()`.
- **Data Export**: Writing processed DataFrames back to CSV files using `.to_csv()` and dropping the index column.

## Solved Problems & Bugs
1. **Unwanted Index Column in Export**:
   - *Problem*: By default, `df.to_csv()` includes the DataFrame index as the first column, which clutters the output file.
   - *Solution*: Passed `index=False` to the `.to_csv()` method to export only the data columns.
2. **Formatting Currency Output**:
   - *Problem*: Floating-point numbers can print with too many decimal places (e.g., `790.0` or `790.00000001`).
   - *Solution*: Used f-strings with formatting (`:.2f`) to restrict console output to two decimal places for currency.

## Syntax & Examples
**Filtering a DataFrame:**
```python
high_value_orders = data[data["Sales"] > 500]
```

**Exporting without the index:**
```python
high_value_orders.to_csv(OUTPUT_FILE_NAME, index=False)
```
