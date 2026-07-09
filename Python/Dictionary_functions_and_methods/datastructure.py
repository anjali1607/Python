# 40. Implement a trie using nested dictionaries.
trie = {}
words = ['cat', 'car']
for word in words:
    node = trie
    for char in word:
        node = node.setdefault(char, {})
    node['$'] = True  # End of word marker
    print('node',node)

print('40node',node)



# # 43. Detect cycles in a graph represented as a dictionary.
# def has_cycle(graph):
#     visited = set()
#     def dfs(node, path):
#         if node in path:
#             return True
#         path.add(node)
#         for neighbor in graph.get(node, []):
#             if dfs(neighbor, path.copy()):
#                 return True
#         return False
#     return any(dfs(n, set()) for n in graph)


# # 46. Use dictionary to memoize recursive function calls.
# memo = {}
# def fib(n):
#     if n in memo:
#         return memo[n]
#     if n <= 1:
#         return n
#     memo[n] = fib(n-1) + fib(n-2)
#     return memo[n]


# # Linear probing example (conceptual)
# if table[index] is occupied:
#     index = (index + 1) % table_size


table = {}

def insert(key, value):
    h = hash(key) % 10
    table.setdefault(h, []).append((key, value))

# Insert keys
insert('apple', 100)
insert('grape', 200)
insert('banana', 150)
insert('peach', 120)
insert('melon', 180)
insert('berry', 90)
insert('apple', 300)  # Duplicate key, same hash

# Print table
for index, bucket in table.items():
    print(f"Index {index}: {bucket}")