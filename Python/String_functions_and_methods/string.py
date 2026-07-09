# Find the first non-repeating character in a string.



for char in "Swiss":
    if "Swiss".count(char) ==1:
        firsrt_non_repeating = char
        break
print(firsrt_non_repeating)  # Output: 'w


# Check if two strings are anagrams using a dictionary or Counter.

a = 'listen'
b = 'silent'

if sorted(a) == sorted(b):
    print(f"{a} and {b} are anagrams")
else:
    print(f"{a} and {b} are not anagrams")


# Remove all characters from a string except alphabets and spaces. 

regex_string = "Hello, World!...123"

cleaned_string = ''
for char in regex_string:
    cleaned_string = ''.join(char for char in regex_string if char.isalpha() or char.isdigit() or char.isspace())

print(cleaned_string)  # Output: 'Hello World'

# Count how many words start with each alphabet in a sentence.
result = {}
sentence = "apple apricot banana avocado berry"
sentence_list = sentence.split()
print(sentence_list)
for word in sentence_list:
    starting_word = word[0] #a
    if word.startswith(starting_word):
        result.setdefault(starting_word,[]).append(word)

print(result)  # Output: {'a': 3, 'b': 2}

# Count how many words start with each alphabet in a sentence.

result = {}
sentence = "apple apricot banana avocado berry"
sentence_list = sentence.split()

for word in sentence_list:
    starting_word = word[0]
    result.setdefault(starting_word, []).append(word)

print(result)
