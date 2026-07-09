
from collections import OrderedDict
shadesofmaroon = OrderedDict()
print(shadesofmaroon)
shadesofmaroon[1] = 'Burgendy'
shadesofmaroon[2] = 'White'
shadesofmaroon[3] = 'Wine'

print(shadesofmaroon)

car_to_be_delivered = ['SUV','XUV','Creta','Breza']

# dd = defaultdict(car_to_be_delivered)
# print(dd.default_factory())


# 28. Implement an LRU (Least Recently Used) cache using `OrderedDict`.


cache = OrderedDict()

def access(key, value):
    cache[key] = value
    cache.move_to_end(key)
    if len(cache) > 3:
        cache.popitem(last=False)

# Simulate access
access('A', 1)   # cache: {'A': 1}
access('B', 2)   # cache: {'A': 1, 'B': 2}
access('C', 3)   # cache: {'A': 1, 'B': 2, 'C': 3}
access('D', 4)   # cache: {'B': 2, 'C': 3, 'D': 4} → 'A' evicted
access('B', 22)  # cache: {'C': 3, 'D': 4, 'B': 22} → 'B' updated & moved
access('E', 5)   # cache: {'D': 4, 'B': 22, 'E': 5} → 'C' evicted
print(cache)

