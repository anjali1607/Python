
## What is Regex?

# **Regular Expressions (Regex)** are patterns used to match strings or parts of strings.
# They are a **powerful tool for searching, extracting, and manipulating text**.

# Python provides the `re` module to work with regular expressions.

# ## 💡 Tips for Writing Good Regex

# 1. **Use raw strings** → Always prefix pattern with `r""` to avoid escape sequence issues.
# 2. **Test incrementally** → Start small, then build complex patterns.
# 3. **Use `re.VERBOSE`** → Write readable regex with comments.
# 4. **Benchmark performance** → Complex regex can be slow.
# 5. **Online testers** → Use tools like [regex101.com](https://regex101.com/) for debugging.
# 6. **Avoid overuse** → Sometimes simple string methods are better.\
# 7. **Document patterns** → Add comments explaining complex regex.
# 8. **Be specific** → Avoid overly broad patterns to reduce false matches.
# 9. **Use grouping and alternation** → For complex patterns, use `()` and `|` effectively.



'''

📘 Basic Concepts and Theory Notes

1. **Importing the `re` module**


import re


### 2. **Core Functions**

| Function        | Description                                        |
| --------------- | -------------------------------------------------- |
| `re.match()`    | Matches pattern **at the beginning** of the string |
| `re.search()`   | Searches for **first occurrence** of pattern       |
| `re.findall()`  | Returns **all matches** as a list                  |
| `re.finditer()` | Returns **iterable of match objects**              |
| `re.sub()`      | Replaces matches with a new string                 |
| `re.split()`    | Splits string by pattern                           |

---

## ⚙️ Common Regex Symbols (Meta Characters)

| Symbol  | Meaning                      | Example                          |      |      |
| ------- | ---------------------------- | -------------------------------- | ---- | ---- |
| `.`     | Any character except newline | `a.c` → matches `abc`, `axc`     |      |      |
| `^`     | Start of string              | `^Hello`                         |      |      |
| `$`     | End of string                | `world$`                         |      |      |
| `*`     | 0 or more repetitions        | `ab*` → `a`, `ab`, `abb`         |      |      |
| `+`     | 1 or more repetitions        | `ab+` → `ab`, `abb`              |      |      |
| `?`     | 0 or 1 occurrence            | `ab?` → `a`, `ab`                |      |      |
| `{n}`   | Exactly n times              | `\d{3}` → `123`                  |      |      |
| `{n,}`  | n or more times              | `\d{2,}`                         |      |      |
| `{n,m}` | Between n and m times        | `\d{2,5}`                        |      |      |
| `[]`    | Character set                | `[abc]` matches `a`, `b`, or `c` |      |      |
| `       | `                            | OR operator                      | `cat | dog` |
| `()`    | Grouping                     | `(ab)+`                          |      |      |
| `\`     | Escape character             | `\.` matches a literal dot `.`   |      |      |

---

## 🔤 Common Character Classes

# | Class | Meaning                           |
# | ----- | --------------------------------- |
# | `\d`  | Digit (0–9)                       |
# | `\D`  | Non-digit                         |
# | `\w`  | Word character (a–z, A–Z, 0–9, _) |
# | `\W`  | Non-word character                |
# | `\s`  | Whitespace                        |
# | `\S`  | Non-whitespace                    |

# ---

## 🧩 Regex Flags (optional parameters)

| Flag                      | Description                        |
| ------------------------- | ---------------------------------- |
| `re.IGNORECASE` or `re.I` | Case-insensitive matching          |
| `re.MULTILINE` or `re.M`  | `^` and `$` match each line        |
| `re.DOTALL` or `re.S`     | `.` matches newline too            |
| `re.VERBOSE` or `re.X`    | Allow readable regex with comments |

---

'''
## 🔍 20 Regex Examples in Python

### 1. Match if string starts with "Hello"


import re
input1 = "Hello World"
print(bool(re.findall(r"^Hello", input1)))


### 2. Search for a word in a sentence

input2 = "Hello world!"
re.search(r"world", input2)




### 3. Find all digits

re.findall(r"\d+", "Order123 costs 4500 INR")


### 4. Split by non-word characters

result4 = re.split(r"\W+", "apple, banana; grape")
print(result4)

### 5. Replace digits with

re.sub(r"\d", "#", "My pin is 4567")


### 6. Match a valid email


pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
re.findall(pattern, "Contact: anjali.sharma@saama.com")


### 7. Extract domain from email


re.findall(r"@(\w+\.\w+)", "mail me at user@example.com")


### 8. Check if a string contains only letters


bool(re.fullmatch(r"[A-Za-z]+", "Python"))


### 9. Find all words starting with ‘a’


re.findall(r"\ba\w*", "apple apricot banana avocado")


### 10. Remove extra spaces


re.sub(r"\s+", " ", "Hello   world   Python")


### 11. Validate a phone number

phonr_number = "123-456-7890"

re.fullmatch(r"\d{3}-\d{3}-\d{4}", "123-456-7890")


### 12. Extract hashtags


re.findall(r"#\w+", "I love #Python and #DataEngineering")


### 13. Case-insensitive search


re.findall(r"python", "Python is fun", re.I)


### 14. Find repeated words


re.findall(r"\b(\w+)\s+\1\b", "This is is a test test")


### 15. Extract dates (dd-mm-yyyy)


re.findall(r"\b\d{2}-\d{2}-\d{4}\b", "Today is 14-10-2025")


### 16. Extract all capital words


re.findall(r"\b[A-Z]{2,}\b", "USA and NASA are agencies")


### 17. Find words ending with ‘ing’


re.findall(r"\w+ing\b", "Running, walking, jumping are fun")


### 18. Match floating-point numbers


re.findall(r"\d+\.\d+", "Values are 3.14, 2.71 and 42")


### 19. Extract URLs


re.findall(r"https?://[^\s]+", "Visit https://openai.com or http://example.org")


### 20. Get everything inside quotes


re.findall(r'"(.*?)"', 'He said "Hello" and left "quickly"')



# Extract email IDs or phone numbers using regex from a text block.

import re
text = 'alice@gmail.com 1234567890 Contact me at'



re.sub(r'\S+@\S+', '', text)  # Remove email addresses
re.sub(r'\b\d{10}\b', '', text)  # Remove 10-digit phone numbers
cleaned_text = re.sub(r'\S+@\S+|\b\d{10}\b', '', text)
print(cleaned_text)  # Output: "Contact me at  or  for more info."print(cleaned_text)  
# Output: "Contact me at  or  for more info.""Contact me at



# Given a sentence, print words in decreasing order of frequency.




