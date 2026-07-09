import pandas as pd

# Sample employee data
data = {
    'name': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Vikram'],
    'age': [24, 32, 45, 29, 38],
    'salary': [55000, 72000, 98000, 60000, 85000],
    'department': ['IT', 'HR', 'Finance', 'Marketing', 'IT'],
    'gender': ['Male', 'Female', 'Male', 'Female', 'Male'],
    'experience': [3, 7, 20, 5, 12],         # in years
    'score': [82, 91, 88, 79, 85]            # out of 100

}

# Create DataFrame
df = pd.DataFrame(data)

# Display the DataFrame
print(df)

### 2. **Initial Exploration**

df.head()         # Preview first few rows
df.info()         # Data types and non-null counts
df.describe()     # Summary stats for numeric columns
df.columns      # List of column names


# Selecting Columns
# You can select specific columns from a DataFrame using the column names.
# Select the 'Name' and 'Age' columns

# selected_columns = df[['Name', 'Age']]
# print(selected_columns)


# Add a new column 'Salary' with random salary values
import random
df['Salary'] = [random.randint(40000, 90000) for _ in range(len(df))]
print(df)
selected_columns = df[['name', 'age']]

### 3. **Data Cleaning**

df.dropna()                       # Remove missing values
df.fillna(0)                      # Fill missing values
# df.rename(columns={'name': 'full_name'}) # Rename columns
df['name'] = df['name'].str.strip()  # Clean strings w SLICERTUJZ

print(df)


### 4. **Filtering and Subsetting**

filtered_data = df[(df['age'] > 25)]    # Conditional filtering
name_sal = df[['name', 'salary']]                # Select specific columns
df.loc[10:20, ['name', 'age']]        # Row and column slicing



# Filter rows where age is >= 25
filtered_df = df.loc[df['age'] >= 25]

#"and": dont use and function  
# df.loc[(df['age'] >= 25) and (df['name'] == 'Alice')]

#  "&": Correct way-
# df.loc[(df['age'] >= 25) & (df['name'] == 'Alice')]
# Wrap conditions in parentheses () when combining multiple conditions.

######################################################################################
# When you use .loc[] on the left-hand side of an assignment, it does update the DataFrame in-place:
# This makes an update directly to the dataframe.
# df.loc[df['age'] >= 25, 'status'] = 'adult'

##################################################################################

# Usage	In-Place Update?
# df.loc[condition]	 No
# df.loc[condition, 'col'] = x	 Yes
# subset = df.loc[condition]	 No
# df.loc[...] = ...	 Yes


# Handle time series data effectively.
# For example, calculate the rolling 7-day average of 'Daily Sales':

# Add a new column 'Salary' with random salary values
import random
df['Salary'] = [random.randint(40000, 90000) for _ in range(len(df))]
print(df)

# df['Rolling_Avg_Sales'] = df['daily_Sales'].rolling(window=7).mean() --there is no daily sales column in our data


### 5. **GroupBy and Aggregation**

df.groupby('department')['salary'].mean()
df_group_by = df.groupby(['gender', 'department']).agg({'salary': ['mean', 'max', 'sum']})

print(df_group_by)
# output
# gender department
                    # mean      max
# Female HR          72000.0  72000
#        Marketing   60000.0  60000
# Male   Finance     98000.0  98000
#        IT          70000.0  85000
# print(df_group_by)

### 6. **Feature Engineering**

df['salary_in_lakhs'] = df['salary'] / 100000
# df['is_senior'] = df['experience'].apply(lambda x: x > 5)


### 7. **Sorting and Ranking**

df.sort_values(by='salary', ascending=False)
df['rank'] = df['score'].rank(method='dense', ascending=False)


# Calculate average score per team
team_scores = df.groupby('department')['score'].mean().reset_index()
# oR 
team_scores = df.groupby('department').agg(avg_score=('score', 'mean')).reset_index()

# df.groupby('A').agg({'B':'mean', 'C':'sum'})

# Identify top performers
top_performers = df[df['score'] > df['score'].quantile(0.90)]


#------------------------------------------------------------------------------------------------------------------
# 1. Concatenating DataFrames Vertically (`axis=0`)


df1 = pd.DataFrame({
    'ID': [1, 2],
    'Name': ['Alice', 'Bob'],
    'Score': [85, None]
})

df2 = pd.DataFrame({
    'ID': [3, 4],
    'Name': ['Charlie', None],
    'Score': [None, 92]
})

concatenated_df = pd.concat([df1, df2], axis=0)
print(concatenated_df)


# **Behavior**:
# - Rows are stacked.
# - `NaN` values are preserved.
# - No alignment or matching is done — just row-wise addition. --kind of union axis =0

# 🧾 **Output**:

#    ID    Name  Score
# 0   1   Alice   85.0
# 1   2     Bob    NaN
# 0   3 Charlie    NaN
# 1   4    None   92.0

#===============================================================================================
### 🧱 `pd.concat(..., axis=1)` — Horizontal Concatenation


df1 = pd.DataFrame({
    'A': [1, None, 3]
})

df2 = pd.DataFrame({
    'B': ['x', 'y']
})

concatenated = pd.concat([df1, df2], axis=1)
print(concatenated)


# 📌 **Behavior**:
# - Columns are added side by side.
# - Index alignment is automatic.
# - Missing rows are filled with `NaN`.

# 🧾 **Output**:

#      A    B
# 0  1.0    x
# 1  NaN    y
# 2  3.0  NaN


#  2. Merging DataFrames on a Common Column (`on='ID'`, `how='inner'`)


df1 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Name': ['Alice', 'Bob', None]
})

df2 = pd.DataFrame({
    'ID': [2, 3, 4],
    'Score': [90, None, 88]
})

merged_df = pd.merge(df1, df2, on='ID', how='inner')
print(merged_df)


# **Behavior**:
# - Only rows with matching `ID` in both DataFrames are kept.
# - `NaN` values in non-key columns are preserved.
# - If `ID` is `NaN`, it’s excluded from the merge.

# **Output**:

#    ID  Name  Score
# 0   2   Bob   90.0
# 1   3  None    NaN


### 🔗 `pd.merge(..., how='outer')` — Full Outer Merge


df1 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Name': ['Alice', 'Bob', 'Cara']
})

df2 = pd.DataFrame({
    'ID': [2, 3, 4],
    'Score': [90, None, 88]
})

merged_outer = pd.merge(df1, df2, on='ID', how='outer')
print(merged_outer)


# 📌 **Behavior**:
# - All rows from both DataFrames are included.
# - `NaN` fills where data is missing.

# 🧾 **Output**:

#    ID   Name  Score
# 0   1  Alice    NaN
# 1   2    Bob   90.0
# 2   3   Cara    NaN
# 3   4    NaN   88.0



### 🔗 `pd.merge(..., how='left')` — Left Join


merged_left = pd.merge(df1, df2, on='ID', how='left')
print(merged_left)


# 📌 **Behavior**:
# - All rows from `df1` are kept.
# - `df2` fills in matching rows.
# - Non-matching rows get `NaN`.

# 🧾 **Output**:

#    ID   Name  Score
# 0   1  Alice    NaN
# 1   2    Bob   90.0
# 2   3   Cara    NaN




### 🔗 `pd.merge(..., how='right')` — Right Join


merged_right = pd.merge(df1, df2, on='ID', how='right')
print(merged_right)


# 📌 **Behavior**:
# - All rows from `df2` are kept.
# - `df1` fills in matching rows.
# - Non-matching rows get `NaN`.

# 🧾 **Output**:

#    ID   Name  Score
# 0   2    Bob   90.0
# 1   3   Cara    NaN
# 2   4    NaN   88.0


#---------------------------------------------------------------------------------------------------------------------------

#  The join() method is designed to merge DataFrames based on their index, not based on columns or rows.
# - It always operates horizontally, aligning df2's columns to df1 based on index values.
# - There's no option to join along axis=0 (rows), so axis=1 is implicitly assumed and not required to be specified

# 3. Joining DataFrames on Index (`how='outer'`)


df1 = pd.DataFrame({
    'Name': ['Alice', 'Bob', None],
    'Score1': [85, None, 77]
}, index=[0, 1, 2])

df2 = pd.DataFrame({
    'Score2': [90, None],
    'Grade': ['A', 'B']
}, index=[1, 2])

joined_df = df1.join(df2, how='outer')
print(joined_df)


# **Behavior**:
# - Index-based alignment.
# - Outer join includes all indices from both DataFrames.
# - `NaN` fills where data is missing.

# **Output**:

#     Name  Score1  Score2 Grade
# 0  Alice    85.0     NaN   NaN
# 1    Bob     NaN    90.0     A
# 2   None    77.0     NaN     B


# -------------------------------------------------------------------------------------------------
### 🧩 `df1.join(df2, how='inner')` — Index-Based Inner Join


df1 = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Cara'],
    'Score1': [85, None, 77]
}, index=[0, 1, 2])

df2 = pd.DataFrame({
    'Score2': [90, None],
    'Grade': ['A', 'B']
}, index=[1, 2])

joined_inner = df1.join(df2, how='inner')
print(joined_inner)


# 📌 **Behavior**:
# - Only indices present in both DataFrames are kept.
# - `NaN` fills missing values in non-key columns.

# 🧾 **Output**:

#    Name  Score1  Score2 Grade
# 1   Bob     NaN    90.0     A
# 2  Cara    77.0     NaN     B


#################################################################################################
#################################################################################################

# # Create a pivot table of average salary by DepartmentName and Age
# pivot_table = pd.pivot_table(merged_df,values='salary', index='DepartmentName', columns='age', aggfunc='mean')
# print(pivot_table)

