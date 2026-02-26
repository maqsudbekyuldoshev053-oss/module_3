"""
closure
decorator
generator # yield, lazy evaluation
iterator # __iter__, __next__
iterable - list, set, dict, str

"""
from functools import wraps
from time import time, sleep
from typing import Optional


def timing(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time()
        result = func(*args, **kwargs)
        end = time()
        print(f'{func.__name__} funksiyasiga {end - start:.2f} seconds vaqt ketdi')
        return result

    return wrapper


def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f'{func.__name__} boshlandi')
        result = func(*args, **kwargs)
        print(f'{func.__name__} tugadi')
        return result

    return wrapper


@logger
@timing
def add(x, y):
    sleep(1)
    return x + y


print(add(4, 5))

@timing
def sub(x, y):
    sleep(2)
    return x - y


@timing
def mul(x, y):
    sleep(1)
    return x * y


@timing
def div(x, y):
    sleep(3)
    return x / y


class Student:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


s1 = Student('Botirjon', 'Botirov')
import os
print(s1.full_name)
print(os.path)
"""
deprecated (print) 3.17.0
deprecated (print) 3.19.0

"""

import sys
import psutil
import os


# iterator protocol
class Iterator:
    def __init__(self, n):
        self.n = n
        self.i = -1

    def __iter__(self):
        return self

    def __next__(self):
        self.i += 1
        if self.i >= self.n:
            raise StopIteration('hello')
        return self.i

#
data = Iterator(5)

for i in data:
    print(i, end=' ')

from time import time, sleep, strftime, strptime
from datetime import date, datetime, timedelta
import shelve

date, datetime, time, timedelta

months = {
    'January': 'Yanvar',
    'December': 'Dekabr'
}


sana1 = '2024-04-05'
sana2 = '2024-4-5'

sana1 = datetime.strptime(sana1, '%Y-%m-%d')
sana2 = datetime.strptime(sana2, '%Y-%m-%d')

if sana1 == sana2:
    print(f'{sana2} teng')
else:
    print(f'{sana1} katta')

datetime.strptime(sana1, '%Y-%m-%d')
datetime.strptime(sana2, '%Y-%m-%d')

print(datetime.time())
print(datetime.now() - timedelta())

current_datetime = datetime.now()
print(current_datetime.fold)
print(current_datetime.fromordinal(10))
print(current_datetime.strftime('%A'))

print(current_datetime.weekday())

print(current_datetime.time())
print(current_datetime.date())
print(current_datetime)

current_datetime = current_datetime.replace(hour=0, minute=0, second=0, microsecond=0)

print(type(current_datetime - datetime.strptime(birth_date, '%Y-%m-%d')))
print((current_datetime - datetime.strptime(birth_date, '%Y-%m-%d')).days)
print(time())
print(datetime.fromtimestamp(1_500_000_000))

s = '2024-11-28'
target = '2025-12-31'

data1 = datetime.strptime(s, '%Y-%m-%d')
data2 = datetime.strptime(target, '%Y-%m-%d')
print((data2 - data1).days)


print(type(data))
print(data)
print(data.year)
print(data.hour)
print(data.second)

current_datetime = datetime.now()
print(current_datetime.strftime('%Y-%m-%d %H:%M:%S.%f'))
print(current_datetime.strftime('%Y-%m-%d') + ' '+ months[current_datetime.strftime('%B')])

# time 20:00
# date 2025-12-03
# datetime 2025-12-03 20:00

# unix, linux - asosiy joyi, yadro - kernel
# 20:12
# 15:12

# UTC
# UTC+5

# print(thread_time())
# print(perf_counter())
# print(process_time())
# print(monotonic())
# print(process_time())



def add(a, b):
    sleep(2)
    return a + b


start = time()
print(start, ' boshlandi')

print('natija: ', add(2, 4))
end = time()
print(f' umumiy ketgan vaqti: {end - start:.2f}')

print(time()) # 19:57 - 1764773874.666314 unix time, posix time, epoch time 1970yil 1-yanvar
print(time()) # 20:02 - 1764773874.666314 unix time, posix time, epoch time 1970yil 1-yanvar


def announce(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print("funksiyadan keyingi ...")
        return result

    return wrapper


@announce
def greet(name):
    return f"Salom, {name}!"


print(greet("Jim"))

announce(greet)('Tommy')

logging, caching, timing

@lru_cache

greet('Tommy')

def func(n):
    c = 0
    while c < n:
        yield c
        c += 1


for i in func(5):
    print(i, end=' ')

list_comprehension = [i for i in range(10)]
set_comprehension = {i for i in range(10)}
dict_comprehension = {i: i for i in range(10)}
generator = (i for i in range(10))

print(sum([i for i in range(10)]))
print(sum(i for i in range(10)))

for i in map(lambda i: i * 2, [i for i in range(10)]):
for i in map(lambda i: i * 2, (i for i in range(10))):
    print(i, end=' ')


for i in t:
    print(i)

l = iter(list(range(1_000_000)))
size = sys.getsizeof(l) / 1024 ** 2
print(f"list size: {size:.2f} MB")

l = list(range(1_000_000))
size = sys.getsizeof(l) / 1024 ** 2
print(f"list size: {size:.2f} MB")

process = psutil.Process(os.getpid())
size = process.memory_info().rss / 1024 ** 2
print(f"Current file size: {size} MB")

s = '1234'
i = iter(s)
print(next(i))

for i in s:
    print(i)

from itertools import cycle, permutations, islice, groupby
class p35_cycle:
    def __init__(self, iterable):
        self.iterable = iterable
        self.index = 0
    def __iter__(self):
        return self
    def __next__(self):
        pass
l = [1, 2, 3, 4]
i = iter(l)

# print(next(l))
# print()

from typing import Optional, Any
from keyword import kwlist

print(kwlist)

"""
as

Keyingi darsda
parametrli decorator
type hinting (typing kutubonasini korish)
kwlist (global,nonlocal)

Homework
1. 
employees = [
    {
        "id: 1,
        "name": "Botir",
        "birth_date": "1990-10-15"
    },
    {
        "id: 2,
        "name": "Gayrat",
        "birth_date": "2000-05-12"
    }
]

eng yaqin tugilgan kun kimnikini shuni chiqaring (Botirni tugilgan kuni 5kun qolgan)

"""


"""
1999-11-03
2000-01-02
2000-12-31
1998-09-29
2002-08-04
2001-02-15
2009-11-24
"""

from datetime import datetime
from pprint import pprint
new_list = []
for i in range(5):
    new_list.append(datetime.strptime(input(), "%Y-%m-%d"))
new_list.sort(key=lambda x: x.day)
new_list.sort(key=lambda x: x.month)
new_list.sort()
pprint(new_list)


from pprint import pprint
from itertools import pairwise
from datetime import datetime, date
new_list = []
for _ in range(7):
    new_list.append(datetime.strptime(input(), "%Y-%m-%d").replace(year=2000).date())
new_list.sort(key=lambda x: (x.month, x.day), reverse=True)
new_list.append(new_list[0].replace(year=new_list[0].year - 1))
data = {}
for a, b in pairwise(new_list):
    data[(a-b).days] = (a, b,)
minimal_day = min(data)
a,b = data[minimal_day]
print(minimal_day)
print(a.strftime("%Y-%m-%d"))
print(b.strftime("%Y-%m-%d"))



n = input()
print(f"Hello {n}")


n = int(input())
if n >= 1200:
    print("Not a noob")
else:
    print("Noob")

import random
n = int(input())
toq_son = random.randrange(1_000_000, 10_000_000, 2)
print(toq_son)

import random
for i in range(100):
    toq_son = random.randrange(1, 100, 1)
    print(toq_son)

import random
toq_son = random.randrange(100_000, 1_000_000, 2)
print(toq_son)


n = int(input())
print("Yahyobek" if n % 2 == 0 else "Asilbek")


s = input()
n = int(input())
if s == "yevro":
    n *= 12000
elif s == "dollar":
    n *= 11000
elif s == "rubl":
    n *= 180
print(n)




