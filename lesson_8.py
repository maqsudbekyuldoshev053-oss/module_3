from itertools import count

class ListNode:
    def __init__(self, value=0, next=None):
        self.val = value
        self.next = next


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
        fast = self.head
        slow = self.head
        count = 0
        while fast and fast.next:
            count += 1
            fast = fast.next.next
            slow = slow.next
        count *= 2
        if fast:
            count += 1
        return count

    def middle_value(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow.val

    def middlle_node(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def insert(self, index: int, value: int) -> None:
        tmp = self.head
        if index == 0:
            self.head = ListNode(value, tmp.next)
            return

        tmp = self.head
        while tmp and tmp.next and index > 1:
            index -= 1
        tmp.next = ListNode(value, tmp.next)

    def func(self):
        # s = ""
        # tmp = self.head
        # while tmp:
        #     s += str(tmp.value)
        #     tmp = tmp.next
        # return int(s, 2)
        tmp = self.head
        a = 0
        while tmp:
            a = a << 1 | tmp.val
            tmp = tmp.next
        return a

    def reverse(self):
        tmp = None
        current = self.head
        while current:
            k = current.next
            current.next = tmp
            tmp = current
            current = k
        self.head = tmp

    def add_two_numbers(self, l1, l2):
        pass

    def palindrome(self):
        s = []
        tmp = self.head
        while tmp:
            s.append(tmp.val)
            tmp = tmp.next
        return s == s[::-1]

    def remove(self, val):
        tmp = ListNode(0)
        tmp = self.head
        current = tmp
        while current.next:
            if current.next.val == val:
                current.next = current.next.next
            else:
                current = current.next
        self.head = tmp.next
        return self.head

    def ll_to_int(self) -> int:
        tmp =  self.head
        k1 = 0
        while tmp:
            k1 = k1 * 10 + tmp.val
            tmp = tmp.next
        return k1

    def int_to_ll(self, val: int) -> None:
        self.head = None
        while val > 0:
            self.head = ListNode(val % 10, self.head)
            val //= 10


    def betwen_zero(self):
        tmp = self.head
        k = tmp
        current = self.head.next
        current_sum = 0
        while current:
            if current.val == 0:
                k.next = ListNode(current_sum)
                k = k.next
                current_sum = 0
            else:
                current_sum += current.val
            current = current.next

        return tmp.next

    def remove_duplicate(self):
        if not self.head:
            return None
        tmp = self.head
        while tmp and tmp.next:
            if tmp.val == tmp.next.val:
                tmp.next = tmp.next.next
            else:
                tmp = tmp.next
        return self.head


    def removeNthFromEnd(self, n:int):
        head = ListNode(0, self.head)
        target = self.head

        for i in range(n):
            target = target.next

        tmp = self.head
        while tmp and target.next:
            tmp = tmp.next
            target = target.next

        tmp.next = tmp.next.next
        return self.head

    def deleteDuplicates(self):
        if self.head is None or self.head and self.head.next is None:
            return self.head
        self.head = ListNode(0, self.head)
        t0 = self.head
        t2 = self.head.next.next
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
        return self.head.next



ll = LinkedList()
# ll.int_to_ll(54)
ll.from_list([1,2,3,3,4,4,5])
print(ll.deleteDuplicates())
# ll.removeNthFromEnd(3)
# print(ll.linked_list_cycle())
# ll.remove_duplicate()
ll.print_ll()
# ll.betwen_zero()
# print(ll.ll_to_int()
# a = 1223
# print(ll.int_to_ll(a))
# ll.print_ll()
# ll.from_list([2, 2, 2, 2])
# ll.insert(2, 3)
# ll.append_left(2)
# ll.print_ll()
# ll.append(1)
# ll.append(1)
# ll.append(2)
# ll.append(3)
# ll.append(3)
# ll.reverse()
# print(ll.palindrome())
# ll.remove(1)
# ll.print_ll()
# ll.append(2)
# ll.append(3)
# print(ll.func())
# ll.append(4)
# print(ll.middlle_node())
# print(ll.middle_value())
# print(ll.length_fast_slow())
# print(ll.find(8))
# print(ll.max_value()
# print(ll.length())


