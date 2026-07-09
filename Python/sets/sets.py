# The `set()` function in Python creates a **set**, which is an unordered collection of **unique, immutable elements**. Here's what it does:

# ---

# ### 🔍 Core Behaviors of `set()`

# - **Removes duplicates**  
#   If you pass a list with repeated values, `set()` keeps only one of each.

# - **Supports fast membership checks**  
#   You can check if an item exists in a set much faster than in a list.

# - **Enables set operations**  
#   Like union (`|`), intersection (`&`), difference (`-`), and symmetric difference (`^`).

# ---

# ### 🧪 Example Behaviors

# - `set([1, 2, 2, 3])` → `{1, 2, 3}`
# - `'a' in set('apple')` → `True` (checks if `'a'` is in the set of characters)
# - `set(list1) & set(list2)` → common elements between two lists

# ---

def common_elements(list1, list2, list3):
    return list(set(list1) & set(list2) & set(list3))

# Example input
a = [1, 2, 3, 4]
b = [2, 3, 5]
c = [0, 2, 3, 6]

# Output
print(common_elements(a, b, c))  # [2, 3]

# Let me know if you want to explore how sets behave with strings, tuples, or how to use them for filtering and deduplication in real-world scenarios.

# From a list of dictionaries, extract all unique values of a specific key.

list_of_dict = [
                {'name': 'Alice', 'age': 30},
                {'name': 'Bob', 'age': 25},
                {'name': 'Alice', 'age': 35} ]

unique_names = set(d['name'] for d in list_of_dict)
print(unique_names)  # Output: {'Alice', 'Bob'}



def extract_unique_values(data, key):
    return list({record[key] for record in data if key in record})

# Example input
data = [
    {'name': 'Alice', 'score': 90},
    {'name': 'Bob', 'score': 85},
    {'name': 'Alice', 'score': 95},
    {'name': 'Charlie', 'score': 85}
]

# Output
unique_names = extract_unique_values(data, 'name')
print(unique_names)  # ['Alice', 'Bob', 'Charlie']
unique_scores = extract_unique_values(data, 'score')
print(unique_scores)  # [90, 85, 95]        