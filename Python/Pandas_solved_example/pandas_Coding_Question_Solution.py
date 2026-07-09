# 🔹 DataFrame Basics
#Read Excel file with multiple sheets.

import pandas as pd

data = pd.read_excel('D:/Projects/Insurance_Dataset/Pharmaceutical_Drug_Sales.csv',sheet_name =None)
# or df = pd.read_excel(file_path, sheet_name=0)

# all_sheets is now a dictionary where keys are sheet names and values are DataFrames
for sheet_name, df in data.items():
    print(f"Sheet name: {sheet_name}")
    print(df.head(4))  # Display first few rows of each sheet


# Drop rows with missing values in specific columns.
data  = pd.dropna(subset =  ['state'])

df.dropna(subset=['name', 'age'], how='all') #all rows are delete where name and age are null



# Rename columns using a mapping dictionary.


# Filter rows using multiple conditions.
# Select rows by index range.
# Replace values using map() and replace().








# Convert column to datetime and extract parts.
# Sort by multiple columns.
# Reset and set index.


import pandas as pd

data = {
    "Category": ["A", "A", "B", "B", "C"],
    "Value": [10, 20, 30, 40, 50]
}
df = pd.DataFrame(data)


# Change column data types.