import asyncio
from time import sleep
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __str__(self):
        return f"{self.val} -> {self.next}"


class LinkedList:

    def __init__(self):
        self.head = None

    def print_ll(self):
        tmp = self.head
        while tmp:
            print(tmp.val, end=' ')
            tmp = tmp.next

    def append(self, val: int) -> None:
        if self.head is None:
            self.head = ListNode(val)
        else:
            tmp = self.head
            while tmp.next:
                tmp = tmp.next
            tmp.next = ListNode(val)

    def length(self) -> int:
        count = 0
        tmp = self.head
        while tmp:
            tmp = tmp.next
            count += 1
        return count

    def sum(self) -> int:
        summa = 0
        tmp = self.head
        while tmp:
            summa += tmp.val
            tmp = tmp.next
        return summa

    def min_value(self) -> int:
        tmp = self.head
        if self.head is None:
            raise ValueError("min() linked list is empty")
        min_value = tmp.val

        while tmp:
            if tmp.val < min_value:
                min_value = tmp.val
            tmp = tmp.next
        return min_value

    def max_value(self):
        tmp = self.head
        if self.head is None:
            raise ValueError("max() linked list is empty")
        max_value = tmp.val

        while tmp:
            if tmp.val > max_value:
                max_value = tmp.val
            tmp = tmp.next
        return max_value

    def find(self, val) -> int:
        tmp = self.head
        count = 1
        while tmp:
            if tmp.val == val:
                return count
            tmp = tmp.next
            count += 1

        return -1

    def append_left(self, val: int) -> None:
        self.head = ListNode(val, self.head)

    def from_list(self, l: list):
        self.head = ListNode(l[0])
        tmp = self.head
        for i in l[1:]:
            new_node = ListNode(i)
            tmp.next = new_node
            tmp = tmp.next

    def length_fast_slow(self):
        slow = self.head
        fast = self.head
        count = 0
        while fast and fast.next:
            count += 1
            slow = slow.next
            fast = fast.next.next
        count *= 2
        if fast:
            count += 1
        return count

    def middle_node(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        return slow

    def insert_with_dummy(self, index: int, val: int) -> None:
        tmp = self.head = ListNode(0, self.head)

        while tmp and tmp.next and index > 0:
            tmp = tmp.next
            index -= 1

        tmp.next = ListNode(val, tmp.next)
        self.head = self.head.next

    def insert(self, index: int, val: int) -> None:
        if index == 0:
            self.head = ListNode(val, self.head)
            return

        tmp = self.head
        while tmp and tmp.next and index > 1:
            tmp = tmp.next
            index -= 1

        tmp.next = ListNode(val, tmp.next)

    def ll_to_int(self) -> int:
        tmp = self.head
        n = 0
        while tmp:
            n = n * 10 + tmp.val
            tmp = tmp.next
        return n

    def int_to_ll(self, n: int) -> None:
        self.head = None
        while n:
            self.head = ListNode(n % 10, self.head)
            n //= 10

    def remove_elements(self, val: int) -> None:
        self.head = ListNode(0, self.head)
        tmp = self.head

        while tmp and tmp.next:
            if tmp.next.val == val:
                tmp.next = tmp.next.next
            else:
                tmp = tmp.next

        self.head = self.head.next

    def delete_duplicates(self) -> Optional[ListNode]:
        self.head = ListNode(0, self.head)
        tmp = self.head

        while tmp and tmp.next:
            if tmp.val == tmp.next.val:
                tmp.next = tmp.next.next
            else:
                tmp = tmp.next

        self.head = self.head.next

    def removeNthFromEnd(self, n: int) -> Optional[ListNode]:
        head = ListNode(0, self.head)
        target = head

        for _ in range(n):
            target = target.next

        tmp = head
        while tmp and target.next:
            tmp = tmp.next
            target = target.next

        tmp.next = tmp.next.next
        return head.next

    def deleteDuplicates(self) -> Optional[ListNode]:
        head = self.head

        if head is None or head and head.next is None:
            return head

        head = ListNode(0, head)
        t0 = head
        t2 = head.next.next

        while t2:
            if t0.next.val == t2.val:
                while t2 and t0.next.val == t2.val:
                    t2 = t2.next

                t0.next = t2
                if t2:
                    t2 = t2.next
            else:
                t0 = t0.next
                t2 = t2.next

        return head.next

    def reverse(self):
        tmp = None
        cur = self.head
        while cur:
            k = cur.next
            cur.next = tmp
            tmp = cur
            cur = k
        self.head = tmp

    def reverse2(self):
        head = self.head
        tmp = None
        while head:
            tmp = ListNode(head.val, tmp)
            head = head.next

    def is_palindrome(self) -> bool:
        slow = self.head
        fast = self.head
        tmp = None
        while fast and fast.next:
            tmp = ListNode(slow.val, tmp)
            fast = fast.next.next
            slow = slow.next

        if fast:
            slow = slow.next

        while tmp:
            if tmp.val != slow.val:
                return False
            tmp = tmp.next
            slow = slow.next

        return True


ll = LinkedList()
ll.from_list([1, 2, 3, 9, 4, 2, 1])
print(ll.is_palindrome())

# ll.print_ll()


# print(ll.deleteDuplicates())

# ll.delete_duplicates()
# ll.print_ll()



from threading import Thread
from datetime import datetime


def write_file(filename, content):
    print('function started', datetime.now())

    sleep(3)
    with open(filename, "w") as f:
        f.write(content)

    print('function finished', datetime.now())


if __name__ == '__main__':
    print(datetime.now())
    # write_file('file.txt', 'valijonni xabari')
    # write_file('file.txt', 'valijonni xabari')
    t1 = Thread(target=write_file, args=('file.txt', 'valijonni xabari'))
    t2 = Thread(target=write_file, args=('file2.txt', 'valijonni xabari'))
    t1.start()
    t2.start()
    sleep(3)
    print(datetime.now())
    print('tugadi')


async def func1():  # coroutine
    await asyncio.sleep(5)


async def func2():  # coroutine
    await asyncio.sleep(2)


async def func3():  # coroutine
    await asyncio.sleep(3)


async def func4():  # coroutine
    await asyncio.sleep(4)


async def main():
    start = time.time()
    await asyncio.gather(func1(), func2(), func3(), func4())
    end = time.time()
    print('toliq tugadi', f" {end - start:.8f} seconds")


if __name__ == '__main__':
    asyncio.run(main())
