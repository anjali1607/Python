#Count Word Frequency in a Sentence
######################################################################################################################

sentence = "data engineering is fun and data is powerful"
# Output: {'data': 2, 'engineering': 1, 'is': 2, 'fun': 1, 'and': 1, 'powerful': 1}
words = []
words = sentence.split(" ")
print(words)

my_dict1 = {}
for word in words:
    my_dict1[word] = my_dict1.get(word,0) +1

print(my_dict1)

###################################################################################################################
# 2 Track AWS Service Usage

services = ['S3', 'EC2', 'Lambda', 'S3', 'Glue', 'Lambda', 'S3']
# Output: {'S3': 3, 'EC2': 1, 'Lambda': 2, 'Glue': 1}

dict_2 = {}

for service in services:
    dict_2[service] = dict_2.get(service,0) +1
    print(dict_2)

############################################################################################################
# 3. Count File Extensions in a Directory Listing
files_with_extension_ = ['data.csv', 'report.pdf', 'image.png', 'data.csv', 'notes.txt', 'image.png']
# Output: {'csv': 2, 'pdf': 1, 'png': 2, 'txt': 1}

extensions_list_ = [] 

my_dict3 = {}

for filename in files_with_extension_:
   files_extensions_ = filename.split('.')[-1]
   extensions_list_.append(files_extensions_)
   
print(extensions_list_)

for extention_ in extensions_list_:
    my_dict3[extention_] = my_dict3.get(extention_,0) +1

print(my_dict3)


#########################################################################################################
#4. Group Students by Grade

students = [('Alice', 'A'), 
            ('Bob', 'B'),
            ('Charlie', 'A'),
            ('David', 'C')]

my_dict4={}
for r_, element_ in students:
    if element_ not in my_dict4:
        my_dict4[element_] = []
        print(my_dict4)
        print(my_dict4[element_])
        my_dict4[element_].append(r_)
        print(my_dict4)

# Output: {'A': ['Alice', 'Charlie'], 'B': ['Bob'], 'C': ['David']}

######################################################################################################################
#Count API Calls per Endpoint

endpoints = ['/login', '/data', '/login', '/data', '/logout', '/data']
# Output: {'/login': 2, '/data': 3, '/logout': 1}

mydict5 = {}

for endpoint in endpoints:
    mydict5[endpoint] = mydict5.get(endpoint,0) +1

print(mydict5)


######################################################################################################################
log = "ERROR: Connection failed"
# Output: {'E': 1, 'R': 2, 'O': 1,
#      ':': 1, 'C': 1, 'o': 1,
#     'n': 2, 'e': 2, 'c': 1,
#     't': 1, 'i': 1, 'f': 1,
#     'a': 1, 'l': 1, 'd': 1}

new_log = log.replace(" ","")
print(new_log)

mydict6= {}

for char in new_log:
    mydict6[char] = mydict6.get(char, 0) +1

print(mydict6)


######################################################################################################################

orders = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']
# Output: {'apple': 3, 'banana': 2, 'orange': 1}

mydict7 = {}

for order in orders:
    mydict7[order] = mydict7.get(order, 0) +1

print(mydict7)

######################################################################################################################


keywords = ['def', 'return', 'if', 'else', 'return', 'def', 'for']
# Output: {'def': 2, 'return': 2, 'if': 1, 'else': 1, 'for': 1}

mydict8 = {}

for keyword_ in keywords:
    mydict8[keyword_] = mydict8.get(keyword_, 0) +1

print(mydict8)
######################################################################################################################

employees = [('Anjali', 'Data'), ('Raj', 'HR'), ('Meera', 'Data'), ('Amit', 'Finance')]
# Output: {'Data': ['Anjali', 'Meera'], 'HR': ['Raj'], 'Finance': ['Amit']}


my_dict9 = {}

for n_ame, department_ in employees:
    if department_ not in my_dict9:
        my_dict9[department_] =[]
    my_dict9[department_].append(n_ame)

print(my_dict9)

#10. Track Frequency of Error Codes

errors = [404, 500, 404, 403, 500, 404]
# Output: {404: 3, 500: 2, 403: 1}

my_dict10 = {}
for e in errors:
    my_dict10[e] = my_dict10.get(e, 0) + 1

print(my_dict10)




    