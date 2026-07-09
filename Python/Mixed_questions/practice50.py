# Given a list of tuples (name, score), return a dictionary grouping scores by name?

student_score  = [('Jason', 80),
                  ('John', 90),
                  ('Jason', 100),
                  ('John',59),
                  ('Thomas', 70)]



# #trying to onvert list of tuples to dictionary
# aggregated_score = dict(student_score)
# print(aggregated_score)


# # Unzipping the dictionary
# k, v = zip(*zipped_dict.items())

# print(list(unzipped_keys))   # ['a', 'b', 'c']
# print(list(unzipped_values)) # [1, 2, 3]


# def grouping_scores(student_score):
aggregated_score = {}

    #looping through each tuple in the list
for key, value in student_score:
    if key not in aggregated_score:
        aggregated_score[key] = [value]  # if the key i.e the name in this case is not present in the dictionary
        
    else: #if the key i.e the name in this case
        # aggregated_score[key] = [value]
        aggregated_score[key].append(value)
        print(aggregated_score[key])

#     return aggregated_score

# result = grouping_scores(student_score)
# print(result)
 


# Flatten a list of lists while removing duplicates.  (e.g present in solved example for list)

list_of_lists = [[1, 2, 3], [4, 5], [1, 2], [6]]
flattened_list = []
# flattened_list = list(set([item for sublist in list_of_lists for item in sublist]))
# print(flattened_list)  # Output: [1, 2, 3, 4, 5, 6]
# print(aggregated_score)         

for sublist in list_of_lists:
    for item in sublist:
        if item not in flattened_list:
            flattened_list.append(item)


# Merge two dictionaries and sum values of common keys.
# Here are three ways to merge two dictionaries and sum the values of common keys in Python:
# 1. Using collections.Counter

from collections import Counter

dict1 = {'a': 10, 'b': 20, 'c': 30}
dict2 = {'b': 15, 'c': 25, 'd': 35}

result = dict(Counter(dict1) + Counter(dict2))
print(result)
# Output: {'a': 10, 'b': 35, 'c': 55, 'd': 35}


# 2. Using Dictionary Comprehension
dict1 = {'a': 10, 'b': 20, 'c': 30}
dict2 = {'b': 15, 'c': 25, 'd': 35}

print('#############################################################################')
print(set(dict1))
print(set(dict1) | set(dict2))

result = {key: dict1.get(key, 0) + dict2.get(key, 0) for key in set(dict1) | set(dict2)}
print(result)
# Output: {'a': 10, 'b': 35, 'c': 55, 'd': 35}


# 3. Using defaultdict
from collections import defaultdict

dict1 = {'a': 10, 'b': 20, 'c': 30}
dict2 = {'b': 15, 'c': 25, 'd': 35}

# 🔍 What’s Happening Here?
# - int → This is the default_factory. It will be used to generate default values for missing keys.
# - dict1 → This is an initial dictionary whose contents are copied into the new defaultdict.
# So result starts with {'a': 1, 'b': 2} and will auto-create 0 for any missing key.

result = defaultdict(int, dict1)
for key, value in dict2.items():
    result[key] = result[key] + value

print(dict(result))
# Output: {'a': 10, 'b': 35, 'c': 55, 'd': 35}

# Each method is efficient and works well for merging dictionaries while summing values of common keys. Choose the one that best fits your coding style!

dict1 = {'a': 10, 'b': 20, 'c': 30}
dict2 = {'b': 15, 'c': 25, 'd': 35}
dict3 = {'a': 5, 'd': 10, 'e': 15}

result = defaultdict(int,dict1,dict2,dict3)
print(result)
# Output: {'a': 15, 'b': 35, 'c': 55, 'd': 45, 'e': 15}


def common_elements(list1, list2, list3):
    return list(set(list1) & set(list2) & set(list3))

# Example input
a = [1, 2, 3, 4]
b = [2, 3, 5]
c = [0, 2, 3, 6]

# Output
print(common_elements(a, b, c))  # [2, 3]


# Sort a list of dictionaries by multiple keys (e.g., by age, then by salary).

employees = [
    {'name': 'Alice', 'age': 30, 'salary': 70000},
    {'name': 'Bob', 'age': 25, 'salary': 50000},
    {'name': 'Charlie', 'age': 30, 'salary': 60000  }
]

sorted_employees = sorted(employees, key=lambda employee: (employee['age'], employee['salary']), reverse=[True,True])
    
print(sorted_employees)

# Output: [{'name': 'Alice', 'age': 30, 'salary': 70000}, {'name': 'Charlie', 'age': 30, 'salary': 60000}, {'name': 'Bob', 'age': 25, 'salary': 50000}] 
# Given a list of strings, return a dictionary mapping each string to its frequency.
strings = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']

def count_string_frequencies(strings):
    frequency = {}
    for s in strings:
        if s in frequency:
            frequency[s] += 1
        else:
            frequency[s] = 1
    return frequency

# Example input
words = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']

# Output
result = count_string_frequencies(words)
print(result)


# Reverse-map a dictionary (swap keys ↔ values) when multiple keys can share a value.
original_dict = {'a': 1, 'b': 2, 'c': 1}
reversed_dict = {}  

for key, value in original_dict.items():
    if value not in reversed_dict:
        reversed_dict[value] = [key]  # Start a new list if the value is not already a key
    else:
        reversed_dict[value].append(key)  # Append to the existing list

# Remove keys with falsy (None, 0, '') values from a dictionary.


data = {'a': 1, 'b': 0, 'c': None, 'd': 4, 'e': ''}
cleaned_data = {k: v for k, v in data.items() if v}  # Keeps only truthy values
print(cleaned_data)  # Output: {'a': 1, 'd': 4}
