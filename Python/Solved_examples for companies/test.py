# original = {'a': 3, 'b': 1, 'c': 2}
# variable = original.items()  # dict_items([('a', 3), ('b', 1), ('c', 2)])

# print(variable)



# #Count the elements in the list 
 
# colours = ['Purple', 'Sunrise yellow', 'white', 'Pink', 'red']

# count_ = 0

# color_ = len(colours)
# print(color_)
	




#Reverse a String

# input_1 =  'hello'
# #  = sorted(input_1)

# output_1 = input_1[::-1]
# print(output_1)




# Check if a String is a Palindrome
input_2 = 'madam' #FLOS JET CRES

is_palindrom = ''

for i in range(-1,-len(input_2)-1,-1):
    is_palindrom = is_palindrom+input_2[i]
    # is_palindrom = is_palindrom+value
print(is_palindrom)

if input_2 == is_palindrom:
    print('String is palindrome')


# Count Vowels and Consonants

# Input: "Hello World" → Output: Vowels: 3, Consonants: 7
input_3 = "Hello World" 

input_3 = input_3.replace(' ', '').lower()
print(input_3)

master_list = ['a','e','i','o','u']
vowel = 0
consonent = 0

for value in input_3:
    if value in master_list:
        vowel +=1
    else: 
        consonent +=1


print('Vowels: '+str(vowel)+', '+'Consonants: '+str(consonent))





# Check if Two Strings are Anagrams

# Input: "listen" and "silent" → Output: True

str_1 = "listen"
str_2 = "silent"

if sorted(str_1) == sorted(str_2):
    print('strings are Anagram')


# Find the First Non-Repeating Character

# Input: "aabbcdde" → Output: 'c'


input_4 = 'aabbcdde'

# break continue     


input_4 = 'aabbcdde'

for value in input_4:
    if input_4.count(value) == 1:
        print(f"First non-repeating character: {value}")
        break
    else:
        print(f"{value} is repeating, skipping...")
        continue

print('************************************************************************************')


# Implement String Compression

input_5 = 'aaabbcc'

# → Output: "a3b2c2"

str_5 = ''
count = 0
for value in input_5:
    if value not in str_5:
        count_ = input_5.count(value)
        final_  = str_5.join(value)
        final_val = final_.join(str(count_))
        print(final_+final_val)




# Longest Common Prefix

# Input: ["flower", "flow", "flight"] → Output: "fl"

def longest_common_prefix(strs):
    if not strs:
        return ""

    prefix = strs[0] #prefix = "flower"

    for word in strs[1:]: #word = 'flow"
        print('Word', word)
        while not word.startswith(prefix):  # not flow.startswith(flower)
            print('Prefix--',prefix)
            prefix = prefix[:-1]
            print('Prefix',prefix)  #represents start: last_second
            if not prefix:
                return ""
    return prefix


# Example
input_list = ["flower", "flow", "flight", "flying", "flaunt"]
result_ = longest_common_prefix(input_list)
print(f"Longest Common Prefix: '{result_}'")

# Check if a String is a Rotation of Another
# Input: "waterbottle" and "erbottlewat" → Output: True
s1 = "waterbottle"
s2 = "erbottlewat"

if len(s1) == len(s2) and s2 in s1 + s1:
    print("True")
else:
    print("False")






# Find All Permutations of a String
# Input: "abc" → Output: ["abc", "acb", "bac", "bca", "cab", "cba"]

# master_string  = 

# Convert a String to Integer (like atoi)
# Input: " -42" → Output: -42

input__ = " -42"
# out_ = 
print(int(input__))



input_ = [1,2,3,4,5,6,7,8,9]

# for i in range(len(input_),3): #i = 0,1,2,
#     #every 3 elements initiate a new list and append to final list 
#     counter = counter+1
#     for value in counter:
#         str_ = str(counter)
#         output_+str_  = input_[i]
#     return ()


input_ = [1, 2, 3, 4, 5, 6, 7, 8, 9]
index =  [0, 1, 2, 3, 4, 5, 6, 7, 8]                              #assumption

# output = [input_[i:i+3] for i in range(0, len(input_), 3)]



# for i in range(0, len(input_), i+3): # here we are only dealing with index 
#     print(i)
#     output = input_[i:i+1] 
#     print(output)
 

input_ = "3abc2de4wxyz1k"

i__ = 0
while i__ < len(input_):
    print(str(i__)+' i for each loop')
    step = int(input_[i__])  # first character is the step
    print('How i changes dynamically',input_[i__])
    i__ = i__+ 1  # move past the digit
    chunk = input_[i__:i__+step]
    print("Chunk:", chunk)
    i__ += step


input_12 = "a3b2c4" 
        #  "012345"
output_12 = "aaabbcccc"
result__= ""

# Concept used 
# m = 'm'
# print(3*m) output  = mmm (3 time m)

for i,value in enumerate(input_12):
    print(i,value)


for i in range(1,len(input_12),2):
    multiplier = int(input_12[i])
    char = input_12[i-1]
    output__ = multiplier*char
    result__ = result__+output__

print(result__)


chemical_formula = "H2O" #or 
chemical_formula_2 = "C6H12O6" 
# Task: Parse and return a dictionary:

# output_cf = {'H': 2, 'O': 1}

output_elements = {}
# for i in range(len(chemical_formula)):
#     if chemical_formula[i].isalpha():
#         output_elements.keys() =  chemical_formula[i]
#     elif chemical_formula.num():
#         output_elements.values() = chemical_formula.get(chemical_formula[i+1],1)

# print(output_elements)

# chemical_formula = "C6H12O6"
# output_elements = {}

i = 0
for i in range(len(chemical_formula)):
    if chemical_formula[i].isalpha():     #[0]                                                                    
        element = chemical_formula[i] #element = 'H'
        i = i+1 #[1]
        count = ""
        while i < len(chemical_formula) and chemical_formula[i].isdigit():
            count = count + chemical_formula[i] #2 of H2O
            i = i+1  #address =2
        output_elements[element] = int(count) if count else 1

print(output_elements)




# 10, 14, 12, 16, 14, 18, ...



i_ =  ['9','8','7','6','5','4','3','2','1']

o_08092025 =''

for i in i_:
    o_08092025 = i_[-1:-1-len(i_):-1]
    
print(o_08092025)


# *Reverse a List*: Write a function to reverse a given list.


#  Find the Middle Element*: Given a list, find the middle element(s).
# Write a function to remove duplicates from a list while preserving the original order.

from math import ceil, floor
# Length of the list
# length = len(i_)  # 9

# # Middle index (zero-based)
# middle_index = length // 2  # 4

# # Middle element
# middle_element = i_[middle_index]  # '5'

i_ =  ['9','8','7','6','5','4','3','2','1','1']

middle_index = len(i_)//2  # Converts round the value in integer
# - / → “Smooth” division (gives float)
# - // → “Floor it!” (gives integer)

ceil_first_element = i_[middle_index]
print(ceil_first_element)


# 4. *Find the Second Largest Element*: Given a list of integers, find the second largest element.

# For this you need to iterte through all items in list
find_second_max = [9,8,7,6,5,4,3,2,1]

first_maximum_value =max(find_second_max)
print(first_maximum_value)

find_second_max.remove(first_maximum_value)
print(max(find_second_max))


# print('first_maximum_value',first_maximum_value)
# second_max_value = 0

# sorted_output = sorted(find_second_max, reverse = True)

# second_highest_element = sorted_output[1]
# print('second_highest_element',second_highest_element)



# 5. *Rotate a List*: Write a function to rotate a list by a given number of positions.

position = 2

lst = [9,8,7,6,5,4,3,2,1]


def rotate_list(lst, positions, direction='right'):
    n = len(lst)
    positions = positions % n  # Handle overflow

    if direction == 'right':
        return lst[-positions:] + lst[:-positions]
    elif direction == 'left':
        return lst[positions:] + lst[:positions]
    else:
        raise ValueError("Direction must be 'left' or 'right'")
    

#. *Find the Maximum Subarray Sum*: Given a list of integers, find the maximum contiguous subarray sum.

print('############################################################################################')
list_of_sub_lists = [
    [1,2,3,4],
    [3,4,5,6],
    [81,0],
    [34,56]
]

final_output = []

# iteratation hough index:

for sublist in list_of_sub_lists:
    output = sum(sublist)
    final_output.append(output)


print(final_output)

    # output = sum(sublist)  # Sum the elements of the sublist
    # final_output.append(output)



# Find the Intersection of Two Lists*:
# Given two lists, find their intersection (common elements).

# Common elements in two list
intersection_list1 = [2,3,4]
intersection_list2 = [2,5,6,7]

# for i in range(len(intersection_list1)):
#     for j in range(len(intersection_list2)):
#         if intersection_list1[i] == intersection_list2[j]:
#             print('Common values',intersection_list1[i])
#         else:
#             print('Common Values do not exist')



for value_intersection in intersection_list1:
    if value_intersection in intersection_list2:
        print('Values matched', value_intersection)


# Find the Maximum Subarray Sum*: 
# Given a list of integers, find the maximum contiguous subarray sum.

arr = [-2, 1, -3, 4, -1, 2, 1, -5]

max_so_far = arr[0]
max_ending_here = arr[0]


for i in range(1,len(arr)):
    max_ending_here = max(arr[i], max_ending_here+arr[i])  #(-2, -2+1) --(-2,1)
    max_so_far = max(max_so_far, max_ending_here)
    
print(max_ending_here, max_so_far)





#Find the Missing Number*: Given a list of integers from 1 to n, find the missing number.
list_of_integers = [1,2,3,4,4,5,6,7,7,8,9,10,10,11,11,12,13,15]

i=1

for i in range(15):
    if i in list_of_integers:
        print('Number exists',i)
    else:    
        print('Integer does not exists',i)

#Count the Frequency of Each Element*: 
duplicate_elemets_list = [1,2,3,4,4,5,6,7,7,8,9,10,10,11,11,12,13,15]
# Write a function to count the frequency of each element in a list.


for value in duplicate_elemets_list:
    output = duplicate_elemets_list.count(value)
    print(value,output)



# Find the Maximum Product of Two Numbers.
# Given a list of integers, find the maximum product of two numbers.

duplicate_elements_list = [68,34,12,45,6]
# duplicate_elements_list =  [0, 1, 2, 3, 4]
# cross join

max_prod = 1


for value in duplicate_elements_list:   #you are referencing element by index
    for value_from_second_list in duplicate_elements_list:
        element_product = value * value_from_second_list
        max_prod = max(max_prod,element_product)
        

print('Final max product:',max_prod)
print(68*68)

# max_prod = 1

# for i in range(len(duplicate_elements_list)):
#     for j in range(len(duplicate_elements_list)):
#         element_product = duplicate_elements_list[i] * duplicate_elements_list[j]
#         max_prod = max(max_prod, element_product)
#         print(max_prod)

# print("Final max product:", max_prod)
# print("68 * 68 =", 68 * 68)


    
# duplicate_elements_list = [1,2,3,4,4,5,6,7,7,8,9,10,10,11,11,12,13,15]

# max_prod = 0

# for i in range(len(duplicate_elements_list)):
#     for j in range(len(duplicate_elements_list)):
#         if 1: #i!=j avoid multiplication for duplicate elements 
#             product = duplicate_elements_list[i] * duplicate_elements_list[j]
#             max_prod = max(max_prod, product)

# print(max_prod)


list_a = [1, 6]
list_b = [1, 2, 3, 4, 5]

print(set(list_a))
is_subset = set(list_a).issubset(set(list_b))

print("Is list_a a subset of list_b?", is_subset)


# Find the Index of the First Occurrence
# Given a list and an element, find the index of the first occurrence of the element.

list_occurence_of_elements = [1,1,67,67, 2, 3, 4, 5]

target = 67

# Using a loop
for i, value in enumerate(list_occurence_of_elements):
    if value == target:
        print("Index of first occurrence of", target, "is", i)
        break  # Stop after finding the first match



# Merge Two Sorted Lists
# Given two sorted lists, merge them into a single sorted list.

list1 = [10, 1, 3, 5, 7,9]
list2 = [2, 4, 6, 8]

merged = []
i = j = 0

while i < len(list1) and j < len(list2):
    if list1[i] < list2[j]:
        merged.append(list1[i])
        i += 1
    else:
        merged.append(list2[j])
        j += 1

# Add remaining elements
merged.extend(list1[i:])
merged.extend(list2[j:])

print("Manually Merged List:", merged)






# Input List of Characters (as a string):
"ADOBECODEBANC"
# Target String:
"ABC"
from collections import Counter

def min_window(source, target):
    if not source or not target:
        return ""

    target_count = Counter(target)
    window_count = {}
    have, need = 0, len(target_count)
    res, res_len = [-1, -1], float("inf")
    left = 0

    for right, char in enumerate(source):
        window_count[char] = window_count.get(char, 0) + 1

        if char in target_count and window_count[char] == target_count[char]:
            have += 1

        while have == need:
            # Update result
            if (right - left + 1) < res_len:
                res = [left, right]
                res_len = right - left + 1

            # Shrink window
            window_count[source[left]] -= 1
            if source[left] in target_count and window_count[source[left]] < target_count[source[left]]:
                have -= 1
            left += 1

    l, r = res
    return source[l:r+1] if res_len != float("inf") else ""

# 🔍 Example usage
source_string = "ADOBECODEBANC"
target_string = "ABC"

print("Minimum window substring:", min_window(source_string, target_string))

def length_of_LIS(nums):
    if not nums:
        return 0

    # Initialize DP array: each element starts with length 1
    dp = [1] * len(nums)
    print(dp)

    # Build up the dp array
    for i in range(len(nums)): #cross join kiya hai yha index ki baat ki hai....
        for j in range(i):
            if nums[i] > nums[j]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)

# 🔍 Example usage
nums = [10, 9, 2, 5, 3, 7, 101, 18]
print("Length of Longest Increasing Subsequence:", length_of_LIS(nums))
