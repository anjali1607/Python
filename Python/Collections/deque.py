from collections import deque,defaultdict,OrderedDict

mylist = [2,3,4,5,6]
dq =deque(mylist)
dq.rotate(-2)
print(mylist)
print(dq)


# dq.appendleft(1)
# print(dq)