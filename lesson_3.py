from http.client import responses
from unicodedata import category
import time


"""
venv + pip

aktivatsiya qilish
source .venv/bin/activate
. .venv/bin/activate

deaktivatsiya qilish
deactivate

venv1 httpx, aiogram
venv2 requests
venv3 python-dotenv

mkdir

python3 -m venv .venv

pipenv
poetry
uv

pypi

php

soft link
python

python -> python3
pip3 install
pip3 uninstall
pip3 freeze
pip3 list


module(python file)
package
library(kutubxona) [requests, httpx]
framework(django, flask, fastapi, web2py)


linux(ubuntu, centos, debian)
"""
import requests
import ujson

"""
GET - malumot olish uchun
"""

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)

if response.status_code == 200:
    print(response.content)
    with open('users.json', 'w') as f:
        ujson.dump(response.json(), f, indent=4)
    print("faylga yozildi")
else:
    print("xatolik yuz berdi")



server_url = 'http://10.30.9.180:8000/api/v1/categories/'


def add_category(name):
    data = {
        'name': name
    }
    response = requests.post(server_url, data)
    if response.status_code == 201:
        print(response.json())
    else:
        print(f'add_category da xato {response.status_code}')


def show_categories():
    response = requests.get(server_url)
    if response.status_code == 200:
        print(response.json())
    else:
        print(f'show_category da xato {response.status_code}')


def change_category(_id, name):
    data = {
        'name': name
    }
    url = f"{server_url}{_id}/"
    response = requests.patch(url, data)
    if response.status_code == 200:
        print(response.json())
    else:
        print(f'change_category da xato {response.status_code}')

def delete_category(_id):
    url = f"{server_url}{_id}/"
    response = requests.delete(url)
    if response.status_code == 204:
        print(response.status_code)
    else:
        print(f'delete_category da xato:{response.status_code}')

add_category('Meva')
show_categories()
# delete_category(100)
change_category(118, 'fruits')



server_url = 'http://10.30.9.180:8000/api/v1/products/'


def add_product(name, price, quantity, category):
    data = {
        'name': name,
        'price': price,
        'quantity': quantity,
        'category': category
    }
    response = requests.post(server_url, data)
    if response.status_code == 201:
        print(response.json())
    else:
        print(f'add_product da xato {response.status_code}')


def show_products():
    response = requests.get(server_url)
    if response.status_code == 200:
        print(response.json())
    else:
        print(f'show_product da xato {response.status_code}')


def change_product(_id, name, price, quantity, category):
    data = {
        'name': name,
        'price': price,
        'quantity': quantity,
        'category': category
    }
    response = requests.patch(f"{server_url}{_id}/", data)
    if response.status_code == 200:
        print(response.json())
    else:
        print(f'change_product da xato {response.status_code}')


def delete_product(_id):
    response = requests.delete(f"{server_url}{_id}/")
    if response.status_code == 204:
        print(response.status_code)
    else:
        print(f'delete_product da xato:{response.status_code}')


add_product('Olma', 12330, 15, 4)
show_products()
# delete_product(100)
change_product(4, 'banan', 15300, 30, 4)





class ApiService:
    def __init__(self):
        self.base_server_url = 'http://10.30.9.180:8000/api/v1/'
        self.product_url = self.base_server_url + 'products/'
        self.category_url = self.base_server_url + 'categories/'

    def add_product(self, **kwargs):
        self.__add(self.product_url, **kwargs)

    def add_category(self, **kwargs):
        self.__add(self.category_url, **kwargs)

    def __add(self, url, **kwargs):
        response = requests.post(url, kwargs)
        if response.status_code == 201:
            print(response.json())
        else:
            print(f"Xatolik {response.status_code}")

    def change(self, url, _id, **kwargs):
        response = requests.patch(f'{self.base_server_url}{url}/{_id}/', kwargs)
        if response.status_code == 200:
            print(response.json())
        else:
            print(f"Xatolik {response.status_code}")


    def change_category(self,_id, **kwargs):
        response = requests.patch(f'{self.category_url}/{_id}/', kwargs)
        if response.status_code == 200:
            print(response.json())
        else:
            print(f"Xatolik {response.status_code}")


    def change_product(self, _id, **kwargs):
        response = requests.patch(f'{self.product_url}/{_id}/', kwargs)
        if response.status_code == 200:
            print(response.json())
        else:
            print(f"Xatolik {response.status_code}")


    def __delete(self, url, _id):
        response = requests.delete(f'{url}{_id}/')
        if response.status_code == 204:
            print("O'chirildi!")
        else:
            print(f"Xatolik {response.status_code}")

    def delete_category(self, _id):
        self.__delete(self.category_url, _id)

    def delete_product(self, _id):
        self.__delete(self.product_url, _id)

    def __show(self, url):
        response = requests.get(url)
        if response.status_code == 200:
            print(response.json())
        else:
            print(f"Xatolik {response.status_code}")

    def show_products(self):
        self.__show(self.product_url)

    def show_categories(self):
        self.__show(self.category_url)


    def delete_all_categories(self):
        response = requests.get(self.category_url)
        categories = response.json()
        for category in categories:
            self.delete_category(category['id'])

        print('Deleted all categories!')

    def delete_all_products(self):
        response = requests.get(self.product_url)
        products = response.json()
        for product in products:
            self.delete_product(product['id'])

        print('Deleted all products!')


service = ApiService()

service.add_category(name='Texnika')
service.show_categories()
service.delete_category(35)
service.delete_all_categories()
service.change_category(_id=3, name='mahsulotlar', price=123333, quantity=34)
service.add_product(name='olma')
service.show_products()
service.delete_product(35)
service.delete_all_products()

service.show_products()
service.show_categories()
show_categories()
show_products()

PRODUCT = 'products'
CATEGORY = 'categories'

change(PRODUCT, 71, price=15_000)
change(PRODUCT, 71, name='Baxmal Olma', quantity=3)
show(PRODUCT)
delete(PRODUCT, 4)
add(PRODUCT, name='qwerty', price=555555, quantity=15, category=2, gayray=1515)

delete_category()

categories (id,name)
products   (id,name,price,quantity,category_id)

add_category('Mevalar')
delete_category(3)
show_categories()
change_category(1, 'Fruits')
show_categories()

"""
Homework

ApiService ichidagi
1. delete_all_products
2. change_product, change_category metodlarini yozish



time
datetime
calendar

https://www.programiz.com/python-programming/generator
https://www.programiz.com/python-programming/iterator
https://www.programiz.com/python-programming/closure
https://www.programiz.com/python-programming/decorator

threading
processing
async

"""


# generator
def sanagich():
    for i in range(1, 5):
        yield i

gen = sanagich()

print(next(gen))  # 1
print(next(gen))  # 2
print(next(gen))  # 3
print(next(gen))  # 4



# iterator
mevalar = ["olma", "banan", "gilos"]

it = iter(mevalar)

print(next(it))  # olma
print(next(it))  # banan
print(next(it))  # gilos

class Sanagich:
    def __init__(self, max):
        self.son = 1
        self.max = max

    def __iter__(self):
        return self

    def next(self):
        if self.son <= self.max:
            javob = self.son
            self.son += 1
            return javob
        else:
            raise StopIteration


sanagich = Sanagich
a = Sanagich(5)
print(a.next())
print(a.next())
print(a.next())
print(a.next())



# closure
def tashqi(x):
    def ichki(y):
        return x + y
    return ichki

plus5 = tashqi(5)
print(plus5(2))  # 7
print(plus5(10)) # 15

# decarator
import time
def vaqt_olchash(funksiya):
    def yangi(*args, **kwargs):
        start = time.time()
        natija = funksiya(*args, **kwargs)
        end = time.time()
        print("Funksiya ishlash vaqti:", end - start, "soniya")
        return natija
    return yangi

@vaqt_olchash
def hisoblash():
    s = 0
    for i in range(1, 1000000):
        s += i
    return s

hisoblash()


# time
print(time.time())        # Hozirgi vaqtni sekundlarda (epochdan)
time.sleep(2)             # 2 soniya kutadi
print(time.localtime())   # Hozirgi vaqtni struktura ko'rinishida
print(time.strftime("%H:%M:%S"))  # Hozirgi vaqtni soat:daqiqa:soniya formatida chiqaradi

# datetime
from datetime import datetime
print(datetime.now())
print(hozir.date())   #  sanani chiqaradi
print(hozir.time())   #  vaqtni chiqaradi

# sana qushish
from datetime import timedelta, datetime
hozir = datetime.now()
ertaga = hozir + timedelta(days=1)
print(ertaga)


# calendar
import calendar
print(calendar.month(2025, 12))
print(calendar.calendar(2026))

import calendar
print(calendar.month(2025, 12))  # 2025 yil dekabr oyining kalendari
print(calendar.isleap(2024))     # Bu yil kabisa yili yoki yo‘qligini tekshiradi
print(calendar.weekday(2025,12,1))  # 1 dekabr 2025 hafta kunini chiqaradi (0=Monday)


# budilnik ovoz chiqaradigan
import time
from datetime import datetime
import winsound  # Windows uchun

alarm_time = input("Budilnik vaqtini kiriting (HH:MM:SS): ")
print(f"Budilnik o‘rnatildi: {alarm_time}")

while True:
    now = datetime.now().strftime("%H:%M:%S")

    if now == alarm_time:
        print("\n📢 Budilnik! Vaqt keldi!")
        # Oddiy beep ovozi
        winsound.Beep(1000, 3000)  # 1000 Hz, 1000 ms (1 soniya)
        break

    time.sleep(1)

# homework
from functools import reduce
from itertools import permutations, combinations
from math import sqrt

cities = {
    "A": (0, 0),
    "B": (2, 3),
    "C": (5, 4),
    "D": (1, 6)
}

f_distance = lambda n1, n2: sqrt((n1[0] - n2[0]) ** 2 + (n1[1] - n2[1]) ** 2)
l = list(cities.values())

summa = list(f_distance(l[i - 1], l[i]) for i in range(1, len(l)))

print(f"Umumiy masofa: {summa=}")

f_distance = lambda n1, n2: sqrt((n1[0] - n2[0]) ** 2 + (n1[1] - n2[1]) ** 2)
l = list(cities.values())

summa = 0
for index, item in enumerate(l[1:], start=1):
    print(l[index - 1], l[index], f_distance(l[index - 1], l[index]))
    summa += f_distance(l[index - 1], l[index])

print(f"Umumiy masofa: {summa}") # 11.23996489063195

for i in permutations(cities.keys(), 2):
    print(i)

print(reduce(lambda n1, n2: sqrt((n1[0] - n2[0]) ** 2 + (n1[1] - n2[1]) ** 2), cities.values()))


l = [1, 2, 3, 4]
print(sum(list(map(lambda i: i ** 2, l))))
print(sum(map(lambda i: i ** 2, l)))

for i in map(lambda i: i ** 2, l):
    print(i)












