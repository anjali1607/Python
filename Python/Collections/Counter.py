
from collections import Counter
#################Counter #####################
# The Counter() Class returns an iterator over elements repeating each as many times as its count.  


# Creating a Counter object from a list
count_list_1 = Counter(['banana', 'apple', 'apple', '']) 
print(count_list_1)


c_string1 = Counter('apple banana apple')
print(c_string1)   

c_string1['orange'] = 0      
print(c_string1)  # Adding an item with a zero count
                  # counter entry with a zero count output Counter({'a': 5, 'p': 4, 'l': 2, 'e': 2, ' ': 2, 'n': 2, 'b': 1, 'orange': 0})
del c_string1['orange']  # del actually removes the entry
print(c_string1)  # Counter({'a': 5, 'p': 4, 'l': 2, 'e': 2, ' ': 2, 'n': 2, 'b': 1})   


# From documentations
# Tally occurrences of words in a list
cnt = Counter()
for word in ['red', 'blue', 'red', 'green', 'blue', 'blue']:
    cnt[word] = 1 + cnt[word]  #if word(key) is found increase value by 1 

cnt
print(cnt)  # Counter({'blue': 3, 'red': 2, 'green': 1})

# Find the ten most common words in Hamlet
import re
words = re.findall(r'\w+', open('hamlet.txt').read().lower())
Counter(words).most_common(10)

#################Elements method#####################
# The elements() method returns an iterator over elements repeating each as many times as its count.    
c_elements = Counter({'apple': 2, 'banana': 1})
print(list(c_elements.elements()))  # ['apple', 'apple', 'banana']

c_elements2 = Counter(a=4, b=2, c=0, d=-2)
sorted(c_elements2.elements())
print(sorted(c_elements2.elements()))  # ['a', 'a', 'a', 'a', 'b', 'b']

#####################Most_common method#####################
# The most_common() method returns a list of the n most common elements and their counts from the most common to the least.
# If n is not specified, it returns all elements in the counter.

c_mostcommon = Counter(('apple', 'banana', 'apple'))
most_common = c_mostcommon.most_common(2)
print(most_common)

# Output: [('a', 5), ('p', 4)]

#####################Subtract method#####################
# The subtract() method is used to subtract element counts from an iterable or from another mapping (   like a dictionary or another Counter).
# Elements are subtracted from an iterable or from another mapping (or counter).  Counts can be reduced below zero.  If a count is reduced to zero or below, the element will still be present in the counter with a count of zero or negative.
# To remove zero and negative counts, use + or & to combine counters.       
subtract_ = Counter(a=4, b=2, c=0, d=-2)
subtract_.subtract(Counter(a=1, b=2, c=3, d=4))
print(subtract_)  # Counter({'a': 3, 'b': 0, 'c': -3, 'd': -6})


# Another example of subtract() method  

c_subtract1 = Counter(a=4, b=2, c=0, d=-2)
c_subtract2 = Counter(a=1, b=2, c=3, d=4)
c_subtract1.subtract(c_subtract2)
print(c_subtract1)  # Counter({'a': 3, 'b': 0, 'c': -3, 'd': -6})                     \


# Other Counter methods     
# c = Counter(a=10, b=5, c=0)
# c.total()


# c.total()                       # total of all counts
# c.clear()                       # reset all counts
# list(c)                         # list unique elements
# set(c)                          # convert to a set
# dict(c)                         # convert to a regular dictionary
# c.items()                       # access the (elem, cnt) pairs
# Counter(dict(list_of_pairs))    # convert from a list of (elem, cnt) pairs
# c.most_common()[:-n-1:-1]       # n least common elements
# +c                              # remove zero and negative counts


# More Counter operations      

c = Counter(a=3, b=1)
d = Counter(a=1, b=2)
c + d                       # add two counters together:  c[x] + d[x]

c - d                       # subtract (keeping only positive counts)

c & d                       # intersection:  min(c[x], d[x])

c | d                       # union:  max(c[x], d[x])

c == d                      # equality:  c[x] == d[x]

c <= d                      # inclusion:  c[x] <= d[x]


# Find the top 3 most common words from a paragraph.