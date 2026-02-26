"""        Maqsudbek Yuldoshev P37- Guruh      """
"""
1999-11-03
2000-01-02
2000-12-31
1998-09-29
2002-08-04
2001-02-15
2009-11-24
"""
# 1
# from datetime import datetime
# new_list = []
# for _ in range(7):
#     new_list.append(datetime.strptime(input(), "%Y-%m-%d").date())
# month_count = {}
# for date_obj in new_list:
#     month = date_obj.month
#     if month in month_count:
#         month_count[month] += 1
#     else:
#         month_count[month] = 1
# max_count = max(month_count.values())
# most_common_months = [month for month, count in month_count.items() if count == max_count]
# print(f"Eng ko'p tug'ilgan kun bo'lgan oy(lar): {most_common_months}")
# print(f"Shu oy(lar)da {max_count} ta xodim tug'ilgan")

# 2



# 3
# import json
# from datetime import datetime, time
# import functools
# import os
# def log_cals(func):
#     @functools.wraps(func)
#     def wrapper(*args, **kwargs):
#           call_info = {
#               "function ": func.__name__,
#               "called_at": datetime.now().strftime("%Y-%m-%d, %H:%M:%S")
#
#          }
#          date = []
#          if os.path.exists ('function_call.json'):
#              with open('function_call.json', 'r') as f:
#                  try:
#                      data = json.load(f)
#                  except json.JSONDecodeError:
#                      data = []
#         data.append(call_info)
#         with open('function_call.json', 'w') as f:
#             json.dump(data, f,indent=4)
#         return func(*args, ** kwargs)
#    return wrapper

# @log_cals
# def say_hello(name):
#     return f"salom{name}"
#
# @log_cals
# def add_number(a, b):
#     return a + b
#
# @log_cals
# def get_now():
#     return datetime.now()
# say_hello('Ali')
# add_number(2, 3)
# getnow()



# 4
# class BankAccount:
#     def __init__(self, owner_name account_number, balance=0):
#         self.owner_name = owner_name
#         self.account_number = account_number
#         self.balance = balance
#
#     def get_balance(self):
#         print(self.balance)
#
#     def put_balance(self, put_summa:int):
#         self.balance += put_summa
#         print(self.balance)
#
#     def pul_chiqarish(self, minus_summa):
#         if self.balance > 0 and self.balance > minus_summa:
#             self.balance -= minus_summa
#             print(self.balance)
#         else:
#             print("Mabllag' yetarli emas!")
#
#     def otkazmalar_tarixi(self):
#         pass
#
# b = BankAccount(12, 120_000)
# b.get_balance()
# b.put_balance(10_000)
# b.pul_chiqarish(10_000)


# 5
# class ListNode:
#     def __init__(self, value=0, next=None):
#         self.val = value
#         self.next = next
#
#
# class LinkedList:
#
#     def __init__(self):
#         self.head = None
#
#     def append(self, val: int) -> None:
#         if self.head is None:
#             self.head = ListNode(val)
#         else:
#             tmp = self.head
#             while tmp.next:
#                 tmp = tmp.next
#             tmp.next = ListNode(val)
#
#     def print_ll(self):
#         tmp = self.head
#         while tmp:
#             print(tmp.val, end=' ')
#             tmp = tmp.next
#         print()
#     def delete_juft_node(self):
#         if not self.head:
#             return self.head
#         while self.head and self.head.val % 2 == 0:
#             self.head = self.head.next
#         tmp = self.head
#         while tmp and tmp.next:
#             if tmp.next.val % 2 == 0:
#                 tmp.next = tmp.next.next
#             else:
#                 tmp = tmp.next
#         return self.head
# ll = LinkedList()
# ll.append(1)
# ll.append(2)
# ll.append(3)
# ll.append(4)
# ll.append(5)
# ll.append(6)
# ll.append(7)
#
# ll.print_ll()
# ll.delete_juft_node()
# ll.print_ll()


























































