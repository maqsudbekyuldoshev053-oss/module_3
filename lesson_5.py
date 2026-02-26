# 1
def gen(N):
    for i in range(N):
        yield i

for x in gen(3):
    print(x)

# 2
def func(a):
    for x in a:
        if x % 2 == 0:
            yield x

l = [1, 2, 3, 4, 5, 6]
for i in func(l):
    print(i)

# 4
def function(k, b):
    def f(x):
        return k * x + b
    return f
f1 = function(2, 3)
print(f1(5))

f2 = function(-1, 10)
print(f2(7))

# 5
def announce(func):
    def wrapper(*args, **kwargs):
        print('Funktsiya  chaqirilmoqda... ')
        return func(*args, **kwargs)
    return wrapper

@announce
def greet(name):
    print(f"Salom, {name}!")

greet('Alijon')

from time import time
print(time())

from  datetime import datetime
s = input("tug'ulgan kuningizni kiritng: ")
s1= datetime.strptime(s, "%Y-%m-%d")
s2 = datetime.now()
print((s2 - s1).days)



from  datetime import datetime, date
s = input("tug'ulgan kuningizni kiritng: ")
s1= datetime.strptime(s, "%Y-%m-%d")
s2 = datetime.now()
print((s1 - s2).days)


from  datetime import datetime, date
s = '2025.12.04'
data = datetime.strptime(s, "%Y.%m.%d")
print(data.month)
print(data.year)
print(data.day)
print(data.hour)
print(data.second)

from time import time
from  datetime import datetime, date
s = datetime.now()
print(s)
print(datetime.fromtimestamp(time()))


# 1.
from datetime import datetime,date
employees = [
    {
        "id": 1,
        "name": "Botir",
        "birth_date": "1990-10-15"
    },
    {
        "id": 2,
        "name": "Gayrat",
        "birth_date": "2000-05-12"
    }
]

data = datetime.now().date()
eng_yaqin_kun = None
min_kun = 999999

for e in employees:
    d = datetime.strptime(e["birth_date"], "%Y-%m-%d")
    d2 = date(data.year, d.month, d.day)

    if d2 < data:
        d2 = date(data.year + 1, d.month, d.day)

    qolgan_kun = (d2 - data).days

    if qolgan_kun < min_kun:
        min_kun = qolgan_kun

print(f'{e["name"]} {min_kun} kun qoldi')







