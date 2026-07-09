# .loc function in pandas is primarily used for label-based indexing and
# selection of data in DataFrames. It allows you to access a group of rows and columns by labels or a boolean array.   
# It is particularly useful when you want to filter data based on specific conditions or 
# when you need to select data using row and column labels.


# Python Slicing and Pandas Loc functions are two different things.
# Note : if stepper is not explicitly given then by default it is always considered as 1 by default
# even if the starting value and end values are negative.
# Start value > Included



# .loc function in pandas is primarily used for label-based indexing and
#  selection of data in DataFrames. It allows you to access a group of rows and columns by labels or a boolean array.   
# It is particularly useful when you want to filter data based on specific conditions or when you need to select data using row and column labels.
# - .loc[] → label-based indexing (uses row/column names).
# - .iloc[] → position-based indexing (uses integer positions, supports negative indices).



# Example usage of .loc function:
import pandas as pd
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 40],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston']
}
df = pd.DataFrame(data)

# Select rows where Age is greater than 30
filtered_df = df.loc[df['Age'] > 30]
print(filtered_df)
# Output:
#       Name  Age     City

# Select specific rows and columns
specific_data = df.loc[1:3:1, ['Name', 'City']]
print(specific_data)
# Output:
#       Name         City
#       Charlie     Chicago
#       David       Houston


# Below are clean, complete study notes for 
# ALL row & column selection syntaxes using 
# `.loc` and `.iloc` in Pandas.
# Nothing important is skipped. 
# Each syntax has a clear example so you can learn + revise easily.



# 📘 Pandas Row & Column Selection – COMPLETE NOTES


import pandas as pd

df = pd.DataFrame({
    "product": ["Laptop", "Mouse", "Keyboard", "Monitor"],
    "price": [70000, 1500, 2500, 12000],
    "stock": [10, 50, 30, 20],
    "category": ["Electronics", "Electronics", "Electronics", "Electronics"]
})

# index = [0, 1, 2, 3]




# 🔹 `.loc` — LABEL BASED SELECTION

### General Syntax


# df.loc[row_labels, column_labels]


## ✅ 1. Row selection using `.loc`

### 1.1 Select a SINGLE row by label
df.loc[0]
### 1.2 Select MULTIPLE rows (list of labels) only row index = 0 and index = 2
df.loc[[0, 2]]

### 1.3 Slice rows by label (end INCLUSIVE)
print(df.loc[0:2])

### 1.4 Select ALL rows
print(df.loc[:])

### 1.5 Select rows using CONDITION (VERY IMPORTANT)
df.loc[df["price"] > 5000]




### 1.6 Conditional rows + selected columns
df.loc[df["stock"] > 20, ["product", "stock"]]




### 1.7 Boolean mask
mask = df["price"] < 10000
df.loc[mask]


### 1.8 Select rows by index name (if index is named)
df.index.name = "row_id"
df.loc[0]


# ❌ Not allowed in `.loc`
# df.loc[::-1]        # step slicing ❌
# df.loc[0:3:1]       # step ❌

print(df.loc[0:3:1] )


## ✅ 2. Column selection using `.loc`

### 2.1 Select ONE column
df.loc[:, "price"]




### 2.2 Select MULTIPLE columns
df.loc[:, ["product", "price"]]




### 2.3 Column slice by label (inclusive)
print(df.loc[:, "product":"stock"])




### 2.4 Column selection using condition
df.loc[:, df.columns.str.contains("price")]



### 2.5 All columns
df.loc[:, :]



## ✅ 3. Row + Column together (MOST USED)
df.loc[0:2, ["product", "price"]]

df.loc[df["price"] > 2000, "product"]



########################################################################################################
########################################################################################################
# 🔹 `.iloc` — POSITION BASED SELECTION

### General Syntax
# df.iloc[row_positions, column_positions]

## ✅ 4. Row selection using `.iloc`

### 4.1 Select SINGLE row by position
df.iloc[0]


### 4.2 Select MULTIPLE rows
print(df.iloc[[0, 2]])

### 4.3 Slice rows (end EXCLUSIVE)
df.iloc[0:3]

### 4.4 Step slicing (ALLOWED)
df.iloc[0:4:2]

### 4.5 Reverse rows
df.iloc[::-1]

### 4.6 All rows
df.iloc[:]

## ✅ 5. Column selection using `.iloc`

### 5.1 Select ONE column
df.iloc[:, 1]

### 5.2 Select MULTIPLE columns
df.iloc[:, [0, 2]]

### 5.3 Column slice
df.iloc[:, 0:3]

### 5.4 Step slicing columns
df.iloc[:, ::2]

## ✅ 6. Row + Column together

import pandas as pd

prod = pd.DataFrame({
    "product": ["Laptop", "Mouse", "Keyboard", "Monitor"],
    "price": [70000, 1500, 2500, 12000],
    "stock": [10, 50, 30, 20],
    "category": ["Electronics", "Electronics", "Electronics", "Electronics"]
})


print(prod.iloc[0:2, 0:2])

print(prod.iloc[[0, 2], [1, 2]])


## ❌ What `.iloc` does NOT allow
# df.iloc[df["price"] > 5000]   # ❌ label-based condition




# # 🧠 CRITICAL DIFFERENCES (EXAM / INTERVIEW)

# | Feature            | `.loc`        | `.iloc` similar to slicing  |
# |  | - |  |
# | Based on           | Labels        | Positions |
# | End index          | Inclusive     | Exclusive |
# | Step slicing       | ❌ Not allowed | ✅ Allowed |
# | condition          | ✅ Yes         | ❌ No      |
# | Reverse rows       | ❌             | ✅         |



# # ✅ Quick Memory Rules

# ### 🔑 `.loc`

# > Think names / labels / conditions


# df.loc[df["price"] > 5000, ["product", "price"]]




# ### 🔑 `.iloc`

# > Think row numbers / positions / slicing


# df.iloc[0:3, 0:2]




# ## ✅ Final Learning Tip

# If you remember just this, you’ll never get confused:

# > `.loc` = what you SEE (labels)
# > `.iloc` = where it IS (positions)



# If you want next:

# * 📌 Common mistakes & traps
# * 📌 Interview questions on loc vs iloc
# * 📌 Real-world analytics examples (sales / API / DB data)

# Just tell me 👍





