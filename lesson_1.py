"""
queue, deque
collections, itertools
(requests, httpx)
response status code
request method

DSA - Data Structure and Algorithm
deque, queue, stack, array, hash table

list(array), dict(hash table)



request method
GET
POST
PUT
PATCH
DELETE


response status code


FIFO (queue, deque) - First In First Out
LIFO (stack) - Last In First Out


"""
from functools import reduce
from itertools import filterfalse, count, groupby, takewhile, dropwhile, cycle, repeat, chain, accumulate, batched, \
    islice, pairwise, tee, zip_longest, starmap, product, permutations, combinations, combinations_with_replacement
from time import sleep



"""
Task
1. 
s = 'salom botirjon dasturrrchi'
eng uzun kelgan belgilarni toping 
(agar uzunligi 1ta bolsa, bunaqasi yoq desin)

"""

s = 'salom botirjon dasturrrchi'
for i in permutations(s):
    print(*i)
print('------')
for i in combinations(s, 3):
    print(*i)

l1 = [1, 2, 3]
l2 = ['A', 'B']
l3 = ['N', 'K']
for i in product(l1, l2, l3):
    print(i)

for i in starmap(lambda *args: args[::-1], [[1, 2, 3, 4], [5, 6, 7, 8]]):
    print(i)
for i in compress([6, 3, 1, 5], [1, 2, 3]):
    print(i)

a = '123'
b = 'alijon'
for i in zip_longest(a, b, fillvalue='#'):
    print(i)

for i in repeat([1,2,3,4], 3):
    print(i)

for i in tee([1,2,3,4], 3):
    print(i)


for a, b in pairwise([1, 2, 3, 4]):
    print(a, b)

l = [1, 2, 3, 4, 5, 6, 7]

print(list(islice(l, 0, 7, 3)))
print(l[0:7:3])

print(list(filterfalse(lambda x: x % 2 == 0, l)))


s = 'pyyythoooyyyyyyn'
for c, i in groupby(s):
    print(c, len(list(i)))
l = [2, 9, 4, 6, 8, 1, 3, 5, 7, 4, 5]
for i in dropwhile(lambda x: x % 2 == 0, l):
    print(i, end=' ')

for i in takewhile(lambda x: x % 2 == 0, l):
    print(i, end=' ')

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(sum(matrix, start=[]))
print(list(chain(*matrix)))
for i in chain([1, 2, 3], [4, 5, 6, 7]):
    print(i, end=' ')
for i in batched([1, 2, 3, 4, 5, 6, 7, 8, 9], 4):
    print(i)


print(reduce(lambda a, b: a + b, [1, 2, 3, 4]))

for i in accumulate([1, 2, 3, 4], lambda a, b: a + b):
    print(i)

l = [1, 2, 3]
for i in repeat(l, 20):
    print(i)
for i in cycle([1, 2, 3]):
    print(i)
    sleep(1)

for i in count(2, 5):
    print(i)
    sleep(2)
from collections import deque, Counter
from queue import Queue


s = ')()'
stack = [')']
for i in s:
    if stack and stack[-1] == '(' and ')' == i:
        stack.pop()
    else:
        stack.append(i)


print(stack)
stack = []
stack.append('A')
stack.append('B')
stack.append('C')

print(not stack) # is_empty

print(stack[0])



l = [1, 2, 3]
d = deque(l)
d.rotate(-2)
print(d)

class List(list):

    def __init__(self, iterable=None):
        super().__init__()
        self[:] = iterable or []

    def rotate(self, n=1):
        n %= len(self)

        for i in range(n):
            last = self.pop()
            self.insert(0, last)

        self[:] = self[-n:] + self[:-n]


l = List([1, 2, 3])
l.rotate(-1)
print(l)

q = Queue(5)
q.put(1)
q.put(2)
q.put(3)

print(q.full())
print(q.empty())
print(q.qsize())
print(q.maxsize)

print(q.queue)
print(q.queue)

while not q.empty():
    print(q.get())

q.get(1)

s1 = 'alla'
s2 = 'valiaa'

# print(dict(Counter(s)))
print(Counter(s2), Counter(s1))
# print(not(Counter(s2) - Counter(s1)))
print(Counter(s2) - Counter(s1))


"""
rotate(4)
1, 2, 3

3, 1, 2
2, 3, 1
1, 2, 3
3, 1, 2

rotate(1)
1, 2, 3

3, 1, 2

"""


class List(list):
    def __init__(self, iterable=None):
        super().__init__()
        self[:] = iterable or []

    def rotate(self, n):

        a = n % len(self)
        for i in range(a):
            last = self.pop()
            self.insert(0, last)

l = List([1, 2, 3])
l.rotate(2)
print(l)

s = '()()'
stack = []
for i in s:
    if stack and stack[-1] == '(' and ')' == i:
        stack.pop()
    else:
        stack.append(i)

print(stack)

from itertools import groupby
s = 'salom botirjon dasturrrchi'
a = ''
for i in groupby(s):

    print(list(i))



a = int(input())
b = int(input())
c = int(input())
print(a**(b**c))



# ((x ** 5) + y) * (y + 2) > x ** 6
x, y = 8, 6
print(((x ** 5) + y) * (y + 2) > x ** 6)



a = 1
b = 2
print(b, a)


from collections import deque, Counter
from itertools import groupby, permutations

from queue import Queue
a = Queue(5)
print(a.full())
print(a.empty())
print(a.qsize())
print(a.maxsize)


stack = []
stack.append('A')
stack.append('b')
stack.append('c')
print(not stack)
print(stack[1])

from itertools import starmap
for i in starmap(lambda i:i * 2, [[1, 2, 3, 4], [5, 6, 7, 8]]):
    print(i)

from itertools import groupby, permutations
1
logs = [
    "ERROR Disk full",
    "ERROR Disk full",
    "INFO User login",
    "INFO User login",
    "WARNING CPU high",
    "ERROR Network",
    "ERROR Network",
    "ERROR Network"
]
for c, i in groupby(logs):
    print(c, len(list(i)))











