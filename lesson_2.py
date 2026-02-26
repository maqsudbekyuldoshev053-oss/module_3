

from math import sqrt
a = int(input())
b = int(input())
urta_arif = (a + b) / 2
urta_geo = sqrt(a * b)
urta_gar = (2 / ((1/a) + (1 / b)))
print(urta_arif)
print(urta_geo)
print(urta_gar)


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

