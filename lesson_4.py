import requests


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

    def delete_category(self, _id):
        self.__delete(self.category_url, _id)

    def delete_product(self, _id):
        self.__delete(self.product_url, _id)

    def __delete(self, url, _id):
        response = requests.delete(f'{url}{_id}/')
        if response.status_code == 204:
            print("O'chirildi!")
        else:
            print(f"Xatolik {response.status_code}")

    def show_products(self):
        self.__show(self.product_url)

    def show_categories(self):
        self.__show(self.category_url)

    def __show(self, url):
        response = requests.get(url)
        if response.status_code == 200:
            print(response.json())
        else:
            print(f"Xatolik {response.status_code}")

    def delete_all_categories(self):
        response = requests.get(self.category_url)
        categories = response.json()
        for category in categories:
            self.delete_category(category['id'])

        print('Deleted all categories!')


service = ApiService()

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

service.add_category(name='Texnika')
service.show_categories()
service.delete_category(35)
service.delete_all_categories()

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
