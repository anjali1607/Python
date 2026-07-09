from collections import defaultdict
#  What is `defaultdict`?
# `defaultdict` is a subclass of ’s built-in `dict` that **automatically creates default values** for missing keys using a **callable** called `default_factory`.


# Whatever we put in bracket for default in defaultdict that datastructure  will be the default value for non-existing keys.
# you will have to specify key explicitly    
# 
# # the second variable necessarily/ compilsorily has to be in the form of key and value pair
# if you want to pass second variable as key     

d = defaultdict(list) #now d will be a list by default
d['fruits'].append('apple') #so now therefore fruits will be key and value will be a list as name of fruit.
d['fruits'].append('banana')
d['vegetables'].append('carrot')

print(d)
print(d['juices'])  # Accessing a missing key

# ###################################################################################################################################

word_count = defaultdict(int)
words = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']

for word in words:
    word_count[word] += 1

print(word_count)

# ###############################################################################################################################################

def default_value():
    return "Not Found"

d = defaultdict(default_value)
d['name'] = 'Alice'

print(d['name'])       # Existing key
print(d['age'])      # Missing key, returns "Not Found"
print(d)            # Shows that 'age' key has been added with default value

# ###################################################################################################################################

# # 29. Use `defaultdict` to group items.
from collections import defaultdict
grouped = defaultdict(list)
data = [('a', 1), ('b', 2), ('a', 3)]
for key, val in data:
    grouped[key].append(val)

print(grouped)  # defaultdict(<class 'list'>, {'a': [1, 3], 'b': [2]})
# ###################################################################################################################################

s = [('yellow', 1), ('blue', 2), ('yellow', 3), ('blue', 4), ('red', 1)]
d = defaultdict(list)
for k, v in s:
    d[k].append(v)

sorted(d.items())

print(sorted(d.items()))  # [('blue', [2, 4]), ('red', [1]), ('yellow', [1, 3])]

# ###################################################################################################################################

# 30. Create a `defaultdict` with a custom default factory.
def default_factory():      
    return 'N/A'    


default_factory = defaultdict(default_factory)
print(default_factory['missing_key'])  # Output: 'N/A'

#default_factory: A callable (e.g., int, list, lambda, custom class) that returns a default value when a key is missing.

# ## 🧬 Core Concept

# d = {}
# print(d['x'])  # KeyError


# ### 🔹 `defaultdict` behavior:

# from collections import defaultdict
# d = defaultdict(int)
# print(d['x'])  # 0 — created automatically


# ## 🧰 Built-in Callables You Can Pass


# Each callable must be invocable with no arguments.

# # | Callable | Returns | Use Case | Example |
# # |----------|---------|----------|---------|
# # | `int`    | `0`     | Counting | `defaultdict(int)` |
# # | `float`  | `0.0`   | Summing | `defaultdict(float)` |
# # | `str`    | `''`    | Empty strings | `defaultdict(str)` |
# # | `list`   | `[]`    | Grouping | `defaultdict(list)` |
# # | `set`    | `set()` | Unique values | `defaultdict(set)` |
# # | `dict`   | `{}`    | Nested dicts | `defaultdict(dict)` |
# # | `bool`   | `False` | Flags | `defaultdict(bool)` |
# # | `tuple`  | `()`    | Empty tuples | `defaultdict(tuple)` |


# ## 🧪 Examples for Each Callable

# ### 1. `defaultdict(int)` — Counting characters

# d = defaultdict(int)
# for ch in "banana":
#     d[ch] += 1
# # {'b': 1, 'a': 3, 'n': 2}


# ### 2. `defaultdict(list)` — Grouping values

# d = defaultdict(list)
# d['a'].append(1)
# d['a'].append(2)
# d['b'].append(3)
# # {'a': [1, 2]}, 'b': [3]}


# ### 3. `defaultdict(set)` — Unique values

# d = defaultdict(set)
# d['x'].add(1)
# d['x'].add(1)
# # {'x': {1}}


# ### 4. `defaultdict(float)` — Summing

# d = defaultdict(float)
# d['score'] += 9.5
# {'score': 9.5}


# ### 5. `defaultdict(str)` — Default empty string

# d = defaultdict(str)
# print(d['missing'])  # ''


# ### 6. `defaultdict(dict)` — Nested dict

# d = defaultdict(dict)
# d['user']['name'] = 'Anjali'
# # {'user': {'name': 'Anjali'}}


# ### 7. `defaultdict(bool)` — Flagging

# d = defaultdict(bool)
# print(d['seen'])  # False


# ### 8. `defaultdict(tuple)` — Default empty tuple

# d = defaultdict(tuple)
# print(d['coords'])  # ()


# ## 🧠 Advanced Callables

# ### 🔹 Lambda

# d = defaultdict(lambda: "Unknown")
# print(d['name'])  # "Unknown"


# ### 🔹 Custom Function

# def default_name():
#     return "Guest"

# d = defaultdict(default_name)
# print(d['user'])  # "Guest"


# ### 🔹 Custom Class
# # 
# # class Counter:
# #     def __init__(self):
# #         self.count = 0

# # d = defaultdict(Counter)
# # d['x'].count += 1
# 

# ## 🧵 Internal Mechanism

# ### 🔹 `default_factory`
# # - Stored as an attribute.
# # - Called when a key is missing.

# # ### 🔹 `__missing__(key)`
# # - Internal method that triggers `default_factory`.

# 

# ## 🧰 All Inherited `dict` Methods

# These work exactly the same in `defaultdict`:

# | Method | Description |
# |--------|-------------|
# | `clear()` | Remove all items |
# | `copy()` | Shallow copy |
# | `fromkeys()` | Create dict from keys |
# | `get(key[, default])` | Safe lookup |
# | `items()` | View of key-value pairs |
# | `keys()` | View of keys |
# | `pop(key[, default])` | Remove key |
# | `popitem()` | Remove last item |
# | `setdefault(key[, default])` | Insert default manually |
# | `update([other])` | Merge another dict |
# | `values()` | View of values |
# | `__contains__()` | `'x' in d` |
# | `__delitem__()` | `del d['x']` |
# | `__getitem__()` | `d['x']` |
# | `__setitem__()` | `d['x'] = val` |
# | `__iter__()` | Iterate over keys |
# | `__len__()` | Number of items |
# | `__repr__()` | String representation |
# | `__eq__()` | Equality comparison |



# ## 🧪 Examples of Key Methods

# ### `.get()` — Safe lookup

# d = defaultdict(int)
# print(d.get('missing'))        # → None
# print(d.get('missing', 99))    # → 99


# ### `.setdefault()` — Manual default

# d = defaultdict(list)
# d.setdefault('x', [1])
# print(d['x'])  # [1]


# ### `.update()` — Merge dicts

# d = defaultdict(int)
# d.update({'a': 10, 'b': 20})


# ## 🧠 defaultdict vs dict.setdefault()

# | Feature | `defaultdict` | `dict.setdefault()` |
# |---------|---------------|---------------------|
# | Auto-inserts missing keys | ✅ | ✅ |
# | Uses callable factory | ✅ | ❌ (manual default) |
# | Cleaner for grouping/counting | ✅ | ❌ |
# | More readable for large-scale use | ✅ | ❌ |



# ## 🧪 Emulating `defaultdict` Manually


# class MyDefaultDict(dict):
#     def __init__(self, factory):
#         super().__init__()
#         self.default_factory = factory

#     def __missing__(self, key):
#         value = self.default_factory()
#         self[key] = value
#         return value



#  1. Example: Passing a Custom `Counter` Class to `defaultdict`

# This shows how you can use a **custom class** as the `default_factory`. Each missing key will instantiate a new `Counter` object.


# from collections import defaultdict

# class Counter:
#     def __init__(self):
#         self.count = 0

# # Each missing key gets a new Counter instance
# d = defaultdict(Counter)
# d['a'].count += 1
# d['b'].count += 2

# print(d['a'].count)  # → 1
# print(d['b'].count)  # → 2


# 🧠 **Teaching Tip**: This is great for modeling per-key state, like tracking user actions or object-specific counters.



# ## 🧩 2. Example: Accessing the `default_factory` Attribute

# You can inspect or even change the factory dynamically:


# from collections import defaultdict

# d = defaultdict(list)
# print(d.default_factory)  # → <class 'list'>

# # Change factory to set
# d.default_factory = set
# d['x'].add(1)
# print(d['x'])  # → {1}


# 🧠 **Teaching Tip**: This shows that `default_factory` is not just a constructor argument — it’s a live attribute you can inspect or modify.



# ✅ With these, your `defaultdict` reference is now **100% complete** — covering all callables, all methods, and all internal behaviors. Would you like me to wrap this into a printable sheet or add trace diagrams for how `default_factory` and `__missing__()` interact during key access?


# You're absolutely right to call that out, Anjali — and I appreciate your precision. Let's complete the picture with **examples for every single method** that `defaultdict` inherits from `dict`, not just the key-related ones. This will give you a **full reference sheet** with **code-ready examples** for teaching, debugging, and interview prep.



# # 🧰 All `defaultdict` Methods — With Examples

# Each example uses `defaultdict` with a relevant `default_factory` to show how the method behaves.



# ## 🔹 `clear()` — Remove all items

# from collections import defaultdict
# d = defaultdict(int, a=1, b=2)
# d.clear()
# print(d)  # → {}




# ## 🔹 `copy()` — Shallow copy

# d = defaultdict(list)
# d['x'].append(1)
# d2 = d.copy()
# print(d2)  # → defaultdict(<class 'list'>, {'x': [1]})




# ## 🔹 `fromkeys()` — Create dict from keys (not a `defaultdict`)

# d = dict.fromkeys(['a', 'b'], 0)
# print(d)  # → {'a': 0, 'b': 0}


# > ⚠️ `fromkeys()` returns a regular `dict`, not a `defaultdict`.



# ## 🔹 `get(key[, default])` — Safe lookup

# d = defaultdict(int)
# print(d.get('missing'))        # → None
# print(d.get('missing', 99))    # → 99




# ## 🔹 `items()` — View of key-value pairs

# d = defaultdict(int)
# d['a'] += 1
# print(list(d.items()))  # → [('a', 1)]




# ## 🔹 `keys()` — View of keys

# d = defaultdict(int)
# d['x'] += 1
# print(list(d.keys()))  # → ['x']




# ## 🔹 `pop(key[, default])` — Remove key

# d = defaultdict(int, a=10)
# print(d.pop('a'))       # → 10
# print(d.pop('b', -1))   # → -1




# ## 🔹 `popitem()` — Remove last inserted item

# d = defaultdict(int)
# d['x'] = 1
# d['y'] = 2
# print(d.popitem())  # → ('y', 2)




# ## 🔹 `setdefault(key[, default])` — Manual default

# d = defaultdict(list)
# d.setdefault('x', [1])
# print(d['x'])  # → [1]




# ## 🔹 `update([other])` — Merge another dict

# d = defaultdict(int)
# d.update({'a': 10, 'b': 20})
# print(d['a'])  # → 10
# print(d['c'])  # → 0 (auto-created)




# ## 🔹 `values()` — View of values

# d = defaultdict(int)
# d['a'] += 1
# print(list(d.values()))  # → [1]




# ## 🔹 `__contains__()` — `'key' in d`

# d = defaultdict(int)
# print('x' in d)  # → False
# d['x'] += 1
# print('x' in d)  # → True




# ## 🔹 `__delitem__()` — Delete key

# d = defaultdict(int)
# d['a'] = 5
# del d['a']
# print(d)  # → {}




# ## 🔹 `__getitem__()` — Access key

# d = defaultdict(int)
# print(d['x'])  # → 0 (auto-created)




# ## 🔹 `__setitem__()` — Assign value

# d = defaultdict(int)
# d['x'] = 99
# print(d['x'])  # → 99




# ## 🔹 `__iter__()` — Iterate over keys

# d = defaultdict(int, a=1, b=2)
# for key in d:
#     print(key)  # → 'a', 'b'




# ## 🔹 `__len__()` — Number of items

# d = defaultdict(int)
# d['x'] = 1
# print(len(d))  # → 1




# ## 🔹 `__repr__()` — String representation

# d = defaultdict(int, x=5)
# print(repr(d))  # → "defaultdict(<class 'int'>, {'x': 5})"




# ## 🔹 `__eq__()` — Equality comparison

# d1 = defaultdict(int, a=1)
# d2 = defaultdict(int, a=1)
# print(d1 == d2)  # → True




# Practice Problems Using `defaultdict`# Here are some practical problems where `defaultdict` can be effectively utilized:    

# Here are 10 practice questions on `defaultdict` in Python:

# *1. Word Frequency*
# Create a `defaultdict` to store the frequency of each word in a given sentence.
input1= "hello world hello"

words = input1.split()
print(words)
# this example shows how you can use a **custom class** as the `default_factory`. 
# Each missing key will instantiate a new `Counter` object.
# this  example is an edge case where second variable is not in the form of key and value pair
# the second variable necessarily/ compilsorily has to be in the form of key and value pair
# if you want to pass second variable as key 

d1 = defaultdict(int, ((word, 0) for word in words))

for key in words:
    d1[key] = d1[key] + 1

print(d1)  

# Output: {'hello': 2, 'world': 1}

# *2. Student Grades*
# Use a `defaultdict` to store student grades, where each student can have multiple grades.
# student_score_input= [('John', 90), ('Jane', 85), ('John', 95)]

student_score_input=[('John', [90]), ('Jane', [85])]

# you can pass is 
# init_data = [('John', [90]), ('Jane', [85])]  # ✅ values are lists
# d = defaultdict(list, init_data)
# d['John'].append(95)

# you cannot pass original score because this are just intergers and
# we cannot append integer with value 
# we want to append to list ,student_score_input because

d2 = defaultdict(list, student_score_input)

for key, values in student_score_input:
    if key in d2:
        d2[key].append(values)
    else:
        d2[key] = [values]

print(d2)

from collections import defaultdict

student_score_input = [('John', 90), ('Jane', 85), ('John', 95)]

# Step 1: Preprocess using setdefault (no function)
grouped = {}
for name, score in student_score_input:
    grouped.setdefault(name, []).append(score)

# Step 2: Pass grouped data into defaultdict
d = defaultdict(list, grouped)

# # Step 3: Access grouped scores
# print(d['John'])  # Output: [90, 95]
# print(d['Jane'])  # Output: [85]
# print(d['Alice']) # Output: [] ← default_factory creates empty list

# Output: `{'John': [90, 95], 'Jane': [85]}`

# 3. Product Inventory
# Create a `defaultdict` to store product inventory, where each product can have multiple quantities.
input3 =  [('Product A', 10), ('Product B', 20), ('Product A', 15)]

d3 = defaultdict(list)
for product, quantity in input3:
    if product in d3: 
        d3[product].append(quantity)
    else: 
        d3[product] = [quantity]
print(d3)

# Output: `{'Product A': [10, 15], 'Product B': [20]}`

# *4. Character Count*
# Use a `defaultdict` to count the frequency of each character in a given string.
input4 =  "hello"
d4 = defaultdict(int)

for char in input4:
    d4[char] = d4[char] + 1
print(d4)

# Output: `{'h': 1, 'e': 1, 'l': 2, 'o': 1}`

# *5. Group Anagrams*
# Create a `defaultdict` to group anagrams together.
input5= ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']

d5 = defaultdict(list)
for word5 in input5:
    key5 = ''.join(sorted(word5))
    d5[key5].append(word5)
print(d5)

# Output: `{'aet': ['eat', 'tea', 'ate'], 'ant': ['tan', 'nat'], 'abt': ['bat']}`

# *6. Student Attendance*
# Use a `defaultdict` to store student attendance, where each student can have multiple attendance records.
input6= [('John', 'present'), ('Jane', 'absent'), ('John', 'present')] 

d6 = defaultdict(list)

for name , status in input6:
    if name not in d6:
        d6[name] = [status]
    else:
        d6[name].append(status)
print(d6)

# Output: `{'John': ['present', 'present'], 'Jane': ['absent']}`




# *7. Word Length*
# Create,,,,,, to store words,,,,, by their length.

d7  = defaultdict(list)
input7 = ['cat', 'dog', 'elephant', 'bird']

for word in input7:
    key7 = len(word)
    if len(word) == key7 and word not in d7[key7]:
        d7[key7].append(word)
print(d7)


# Output: `{3: ['cat', 'dog', 'bird'], 8: ['elephant']}`

# *8. Product Reviews*
# Use a `defaultdict` to store product reviews, where each product can have multiple reviews.
input8 = [('Product A', 5), ('Product B', 4), ('Product A', 5)]
# Output: `{'Product A': [5, 5], 'Product B': [4]}`

d8 = defaultdict(list)

for product_, value_ in input8:
        if product not in d8:
            d8[product_] = [value_]
        else:
            d8[product_].append(value_)

print(d8)
# Output: `{'Product A': [5, 5], 'Product B': [4]}`


# *9. City Population*
# Create a `defaultdict` to store city populations, where each city can have multiple population records.
input9= [('New York', 1000), ('Los Angeles', 2000), ('New York', 1500)]
# Output: `{'New York': [1000, 1500], 'Los Angeles': [2000]}`

for city, population in input9:
    d9 = defaultdict(list)
    if city not in d9:
        d9[city] = [population]
    else:
        d9[city].append(population) 




# *10. Letter Frequency*
# Use a `defaultdict` to count the frequency of each letter in a given string, ignoring case and non-letter characters.
# Input: "Hello, World!"
# Output: `{'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}`


input10 = "Hello, World!"
d10 = defaultdict(int)          
for char in input10.lower():
    if char.isalpha():  # Check if the character is a letter
        d10[char] = d10[char] + 1

print(d10)