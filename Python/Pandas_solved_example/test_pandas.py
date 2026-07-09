import pandas as pd

data = {
    "Category": ["A", "A", "B", "B", "C"],
    "Value": [10, 20, 30, 40, 50]
}
df = pd.DataFrame(data)


# grouped = df.groupby("Category").agg(
#     total_value=("Value", "sum")
# ).reset_index()

# print(grouped)

# grouped = df.groupby("Category")["Value"].sum().reset_index()
# grouped = grouped.rename(columns={"Value": "total_value"})

# print(grouped)


# Find out the duplicate characters with their 
# count of occurrences in the same order.

duplicate_characters = {}

count = 0 
s = 'programming'

for char in s:
    duplicate_characters[char] = duplicate_characters.get(char,0)+1 

print(duplicate_characters)

    # if char not in duplicate_characters:
    #     duplicate_characters[char] = duplicate_characters.get(char,0)
    #     print(duplicate_characters)
    # else:
    #     duplicate_characters[char] = duplicate_characters.get(char,0)+1 
    #     print(duplicate_characters)

for k,v in duplicate_characters.items():
    if v > 1: 
        print(f"{k}: {v}")
        # print("{} : {}".format(k,v))




