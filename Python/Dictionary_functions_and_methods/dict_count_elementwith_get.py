# 1. Create a dictionary with three key-value pairs.
my_dict = {
            'Name': 'Alice',
            'Age': 26,
            'City': 'Alaska'
          }

# 2. Access the value of a specific key in a dictionary.
print(my_dict['Name'])


# 3. Add a new key-value pair to an existing dictionary.
my_dict['profession'] = 'Data Engineer'
print(my_dict)

# 4. Update the value of an existing key.
my_dict['Age'] = 25
print(my_dict)

# 5. Delete a key from a dictionary using `del`.
del my_dict['Age']
print(my_dict)

# 6. Use `.get()` to safely retrieve a value.
retrieve_value = my_dict.get('Name','Not found')
print(retrieve_value)

# 7. Check if a key exists using `in`.
if 'Name' in my_dict:
    print("Key exists")

# 8. Iterate over keys using a `for` loop.
for keys in my_dict.keys():
    print('Keys  are as follows :', keys)

#o/p:
# Keys  are as follows : Name
# Keys  are as follows : City
# Keys  are as follows : profession


# 9. Iterate over values using `.values()`.
for value in my_dict.values():  
    print('9Values  are as follows :', value)

#o/p :
# 9Values  are as follows : Alice
# 9Values  are as follows : Alaska
# 9Values  are as follows : Data Engineer

# 10. Iterate over key-value pairs using `.items()`.
for key, value in my_dict.items():
    print('Keys are : ', key,'Values are : ', value)
    print(f"{key}: {value}")

# 11. Find the length of a dictionary.
mydict_len = len(my_dict)
print(mydict_len) #o/p = 3


# 12. Create a dictionary from two lists using `zip()`.
keys = ['a', 'b', 'c']
values = [1, 2, 3]
zipped_dict = dict(zip(keys, values))
print(zipped_dict)  #o/p  = {'a': 1, 'b': 2, 'c': 3}

# 13. Use dictionary comprehension to square values from 2 different list.
values = [1,2,3,4,5]
keys = [1,2,3,4,5]
print({keys: values**2 for keys,values in zip(keys,values )})  #Note the Curly braces used here for  Dicionary

#or nums = [1, 2, 3]
#squared = {x: x**2 for x in nums}

# 14. Merge two dictionaries using `update()`.

dict1 = {1:1}
dict2 = {2:2}
dict1.update(dict2)
print('solution for 14')
print(dict1)


# 15. Clear all items from a dictionary.
dict2.clear()
print('empty dict ', dict2)

# 16. Count character frequency in a string using a dictionary.
s = "dictionary"
mydict = {}
for char in "dictionary":
    print(char)
    mydict[char] = mydict.get(char, 0) + 1
print(mydict[char])
print(mydict)


print('# 17. Swapping keys and values in a dictionary.')
original = {'a': 1, 'b': 2}
reversed_dict = {v: k for k, v in original.items()}
print(reversed_dict)


print('reversed_logicprint_# Swapping keys and values in a dictionary.')

original = {'a': 1, 'b': 2}

print('################################################',original.items()) #--dict_items([('a', 1), ('b', 2)])
print('upon listing ################################################',list(original.items())) #--dict_items[('a', 1), ('b', 2)]
print('upon reversing ################################################',reversed(list(original.items()))) #--encoded text
#that why we need to put it in ict function
reversed_logic_2 = dict(reversed(list(original.items())))

print(reversed_logic_2)

# 18. 
print('Sort a dictionry by keys.')
sorted_by_keys = dict(sorted(original.items()))
print(sorted_by_keys)

# 19. Sort a dictionary by values.
# 19. Sort a dictionary by values.
# explaination key=lambda item: item[1]: This is the most crucial part. The key argument tells the sorted() function what to sort by.

# lambda item: item[1] is a small, anonymous function.
#  It takes a single argument, item, which represents each tuple from 
# original.items().
# item[1] accesses the second element of the tuple.
# For a key-value tuple like ('a', 1), item[1] is 1.
# So, this lambda function tells sorted() to use the value of each key-value pair as the sorting criterion.
sorted_by_values = dict(sorted(original.items(), key=lambda item: item[1]))


# Summing all the keys by default 
math_dict = {1:1, 2:5, 3:4}
# adds up all the heys
print(sum(math_dict))

# 20. Find the key with the maximum value.
# explaination :retirve the  key with max value
max_key = max(original, key=original.get)




# 21. Find the key with the minimum value.
min_key = min(original, key=original.get)

# 22. Remove duplicates from dictionary values.
d = {'a': 1, 'b': 2, 'c': 1}
mydict22 = {}
for k, v in d.items():
    if v not in mydict22.values():
        mydict22[k] = v

# 23. Convert a list of tuples into a dictionary.
tuples = [('a', 1), ('b', 2)]
dict_from_tuples = dict(tuples)
print(dict_from_tuples)

# 24. Convert a dictionary into a list of tuples.
tuple_list = list(original.items())
print(tuple_list)

# 25. Group elements by frequency using a dictionary.
lst = [1, 2, 2, 3, 3, 3]
freq = {}
for item in lst:
    freq[item] = freq.get(item, 0) + 1
print(25,freq)

# 26. Create a nested dictionary for student records.
students = {
    '101': {'name': 'Anjali', 'marks': 92},
    '102': {'name': 'Rahul', 'marks': 85}
}

# Access values in a nested dictionary.
print(students['101']['marks'])  # Output: 92


# 27. Flatten a nested dictionary.
flated_dict = {}
for outer_key, inner_dict in students.items():
    for inner_key, value in inner_dict.items():
        flated_dict[f"{outer_key}_{inner_key}"] = value
        print(27,flated_dict)


#28 flatten a dictionary: 
my_dict = {
 'employee': {'name' : 'Anjali'},
 'email' : {'email': 'asharma@gmaiil.com' }
}

for outer_key, inner_dict in my_dict.items():
    for inner_key, value in inner_dict.items():
        print(28,value)

        flated_dict[f"{outer_key}_{inner_key}"] = value
        print(28,flated_dict)        

# 32. Create a dictionary from a string where keys are words and values are lengths.
sentence = "data engineering rocks"
word_lengths = {word: len(word) for word in sentence.split()}
print('32. Create a dictionary from a string where keys are words and values are lengths',word_lengths)

# 33. Filter dictionary to keep only items with values above a threshold.
scores = {'A': 90, 'B': 75, 'C': 60}
filtered = {k: v for k, v in scores.items() if v > 70}

# 34. Swap keys and values in a dictionary with duplicate values.
d = {'a': 1, 'b': 2, 'c': 1}
swapped = {}
for k, v in d.items():
    swapped.setdefault(v, []).append(k)
print(swapped)

# 35. Create a dictionary with keys as letters and values as their ASCII codes.
ascii_map = {char: ord(char) for char in 'abcde'}
print(ascii_map)


# # 39. Use dictionary to track state transitions in a finite state machine.
# fsm = {
#     'idle': {'start': 'running'},
#     'running': {'stop': 'idle'}
# }
# state = 'idle'--⬇️
# state = fsm[state]['start']  # Output: 'running'


# 41. Use dictionary to count word co-occurrence in a corpus.
corpus = [['data', 'science'], ['data', 'engineering']]
co_occurrence = {}
for value_1 in corpus:
    for word in value_1:
        co_occurrence.setdefault(word, set()).update(value_1)
        print(word, co_occurrence)

print('co_occurrence',co_occurrence)

for value_1 in corpus:
    for word1 in value_1:
        for word2 in value_1:
            if word1 != word2:
                co_occurrence.setdefault(word1, set()).add(word2)


# 42. Serialize and deserialize a dictionary to JSON.
import json
d = {'name': 'ABCABCABC'}
json_str = json.dumps(d)
print(json_str)
restored = json.loads(json_str)
print(restored)



##############################################################################################
# | Purpose              | Syntax                            | Example                      | Output                        |
# | -------------------- | --------------------------------- | ---------------------------- | ----------------------------- |
# | Default `None`       | `dict.fromkeys(keys)`             | `dict.fromkeys(['a','b'])`   | `{'a': None, 'b': None}`      |
# | Custom default       | `dict.fromkeys(keys, 0)`          | `dict.fromkeys(['x','y'],0)` | `{'x': 0, 'y': 0}`            |
# | With mutable         | `dict.fromkeys(keys, [])`         | ⚠ shared list                | `{'x': [], 'y': [], 'z': []}` |
# | With string iterable | `dict.fromkeys('AB', 1)`          |                              | `{'A': 1, 'B': 1}`            |
# | With range           | `dict.fromkeys(range(1,4), 'NA')` |                              | `{1:'NA',2:'NA',3:'NA'}`      |



# 44. Use dictionary to store adjacency list of a graph.
graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': [],
    'D': []
}


# 45. Implement a simple key-value store with TTL (time-to-live).
import time
store = {}
ttl = {}
def set_key(k, v, seconds):
    store[k] = v
    ttl[k] = time.time() + seconds
def get_key(k):
    if time.time() < ttl.get(k, 0):
        return store[k]
    return None




# 47. Build an inverted index using dictionaries.
docs = {1: "data science", 2: "data engineering"}
index = {}
for doc_id, text in docs.items():
    for word in text.split():
        index.setdefault(word, []).append(doc_id)

print(index)


# 48. Use dictionary to simulate a hash table with collision handling.
table = {}
def insert(key, value):
    h = hash(key) % 10
    table.setdefault(h, []).append((key, value))


# # 49. Create a dictionary that maps column names to data types in a CSV.
# import csv
# with open('data.csv') as f:
#     reader = csv.DictReader(f)
#     types = {field: type(next(reader)[field]).__name__ for field in reader.fieldnames}


# 50. Use dictionary to track frequency of API calls per user.
# api_calls = {}
# def log_call(user):
#     api_calls[user] = api_calls.get(user, 0) + 1

import pandas as pd

employee_sales = {
    "E101": {"name": "Ravi", "region": "North", "sales": [1200, 1500, 1100]},
    "E102": {"name": "Priya", "region": "South", "sales": [1000, 950]},
    "E103": {"name": "Amit", "region": "North", "sales": []},
    "E104": {"name": "Neha", "region": "West", "sales": [2000, 1800, 2200]},
    "E105": {"name": "Kiran", "region": "South", "sales": [1300]}
}


#total sales per employee

# df = pd.DataFrame(employee_sales)

# for employee in employee_sales:
#     employee_sales[employee]['total_sales'] = 
#     print(employee_sales)

for employee in employee_sales:
    employee_sales[employee]['total_sales'] = sum(employee_sales[employee]['sales']) if employee_sales[employee]['sales'] else 0
    print(employee_sales[employee]['total_sales'])


#Provide by Copilot:
def compute_total_sales(data):
    for emp_id, details in data.items():
        details['total_sales'] = sum(details['sales']) if details['sales'] else 0
        print(details)
    return data

# final_df = df.pivot(index = df.columns ,
#                    columns = df.index)

