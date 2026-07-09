project_utilities = {
'Language1' : 'Python',
'Framework' : 'Pyspark',
'Tools' : 'VS Code'
}


# Access value of specific key 

print(project_utilities['Language1'])

# Adding a new key values pair
project_utilities['Testing Framework'] = 'pytest' 


# 4. Update the value of an existing key.
project_utilities['Tools'] = 'Visual Studio Code'


# 5. Delete a key from a dictionary using `del`.
del project_utilities['Testing Framework']


# 6 Retrive a Value:
project_utilities['Language1'] = project_utilities.get('Language1', 'Nolanguage found')


# 7. Check if a key exists using `in`.

for key in project_utilities:
    print(key, 'Key exists')


# 8. Iterate over keys using a `for` loop.

for key in project_utilities.keys():
    print(key)

for value in project_utilities.values():
    print(key)



# 10. Iterate over key-value pairs 

for key, value in project_utilities.items(): #Listof tuples of keys and values 
    print(key, value)

print(project_utilities.items())

# 11. Find the length of a dictionary.
print(len(project_utilities))


# 12. Create a dictionary from two lists using `zip()`.
keys = [1,2,3]
values = ['Alice', 'Bob', 'Charlie']

print({key: value for key, value in (zip(keys,values))})
zipped_dict = dict(zip(key,value))

print(zipped_dict)

print(project_utilities)

# 13. Merge two dictionaries using `update()`.
project_utilities.update({'environment': ['dev','prod']})

# 14. Clear all items from a dictionary.
del project_utilities['environment']

# 15. Count character frequency in a string using a dictionary.
spell = "dictionary"

s={}
for char in spell:
    s[char] = s.get(char,0) +1

print(s)

# 16. Swapping keys and values in a dictionary.

print({v : k  for k, v in project_utilities.items()})

# 17 Reversing a dictionary
print(dict(reversed(list(project_utilities.items()))))


# 18. Sort a dictionry by keys. alphabetically sorts keys
print(dict(sorted(project_utilities.items())))


# 19. Sort a dictionary by values.
# explaination key=lambda item: item[1]: This is the most crucial part. The key argument tells the sorted() function what to sort by.

# lambda item: item[1] is a small, anonymous function.
#  It takes a single argument, item, which represents each tuple from 
# original.items().
# item[1] accesses the second element of the tuple.
# For a key-value tuple like ('a', 1), item[1] is 1.
# So, this lambda function tells sorted() to use the value of each key-value pair as the sorting criterion.


print(dict(sorted(project_utilities.items()), key = lambda item: item[1]))

# 20. Find the key with the maximum value.
# explaination :retirve the  key with max value

math_dict = {1:1, 2:5, 3:4}
# adds up all the heys
print(sum(math_dict))


# 20. Find the key with the maximum value.
max_key = max(math_dict, key=math_dict.get)
print(max_key)

min_key = min(math_dict, key=math_dict.get)

# This will sum the values of the dictionary
total_sum = sum(math_dict.values())

print(total_sum)
# Output: 6

# # 22. Remove duplicates from dictionary values.
# d = {'a': 1, 'b': 2, 'c': 1}

# mydict_21 = {}

# for k,v in mydict_21():
#     if v not in mydict_21.values():
#         mydict_21[k] = v 

# 23. Convert a list of tuples into a dictionary.
convert_to_dict = [(1,1),
                   (2,2),
                   (3,3)]

converted_to_dict =dict(convert_to_dict)
print(converted_to_dict)

# 24. Convert a dictionary into a list of tuples.
print(list(converted_to_dict.items()))


# 25. Group elements by frequency using a dictionary.
lst = [1, 2, 2, 3, 3, 3]
grouped_dict = {}
for item in lst:
    grouped_dict[item] = grouped_dict.get(item,0) +1

print(grouped_dict)

# 26. Create a nested dictionary for student records.
student_record= {
    'student_1' : {'id' : 1 , 'name' : 'Alice'},
    'student_2' : {'id' : 2 , 'name' : 'Alexa'}
}

print(student_record)

# 27. Access values in a nested dictionary.
print(student_record['student_2']['name'])


# 28. Flatten a nested dictionary.

flatten_dict = {}

for outer_key, inner_value in student_record.items():
    for inner_key, value in inner_value.items():
        flatten_dict[f"{outer_key}_{inner_value}"] = value
        print(flatten_dict)

print(flatten_dict)


# 32. Create a dictionary from a string where keys are words and values are lengths.
sentence = "data engineering rocks"

sentence_without_stripe = sentence.strip().replace(' ','')
print(sentence_without_stripe)

word_count = {}

for word in sentence_without_stripe:
    word_count[word] = word_count.get(word ,0) +1

print(word_count)

# 33. Filter dictionary to keep only items with values above a threshold.
scores = {'A': 90, 'B': 75, 'C': 60}

filtered_score = {k:v for k,v in scores.items() if v >= 75}
print(filtered_score)

# 34. Swap keys and values in a dictionary with duplicate values.
#group keys by duplicate values 

d = {'a': 1, 'b': 2, 'c': 1}

swapped  = {}
for k, v in d.items():
    swapped.setdefault(v, []).append(k)

print(swapped)


# 35. Create a dictionary with keys as letters and values as their ASCII codes.
ascii_map  = {char: ord(char) for char in 'ABCDE'}
print(ascii_map)

