class Node:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next

    def __str__(self):
        return f"{self.value} -> {self.next}"


class LinkedList:

    def __init__(self):
        self.head = None

    def print_ll(self):
        tmp = self.head
        while tmp:
            print(tmp.value, end=' ')
            tmp = tmp.next

    def append(self, val: int) -> None:
        if self.head is None:
            self.head = Node(val)
        else:
            tmp = self.head
            while tmp.next:
                tmp = tmp.next
            tmp.next = Node(val)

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
            summa += tmp.value
            tmp = tmp.next
        return summa

    def min_value(self) -> int:
        tmp = self.head
        if self.head is None:
            raise ValueError("min() linked list is empty")
        min_value = tmp.value

        while tmp:
            if tmp.value < min_value:
                min_value = tmp.value
            tmp = tmp.next
        return min_value

    def max_value(self):
        tmp = self.head
        if self.head is None:
            raise ValueError("max() linked list is empty")
        max_value = tmp.value

        while tmp:
            if tmp.value > max_value:
                max_value = tmp.value
            tmp = tmp.next
        return max_value

    def find(self, val) -> int:
        tmp = self.head
        count = 1
        while tmp:
            if tmp.value == val:
                return count
            tmp = tmp.next
            count += 1

        return -1

    def append_left(self, val: int) -> None:
        self.head = Node(val, self.head)

    def from_list(self, l: list):
        self.head = Node(l[0])
        tmp = self.head
        for i in l[1:]:
            new_node = Node(i)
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
        tmp = self.head = Node(0, self.head)

        while tmp and tmp.next and index > 0:
            tmp = tmp.next
            index -= 1

        tmp.next = Node(val, tmp.next)
        self.head = self.head.next

    def insert(self, index: int, val: int) -> None:
        if index == 0:
            self.head = Node(val, self.head)
            return

        tmp = self.head
        while tmp and tmp.next and index > 1:
            tmp = tmp.next
            index -= 1

        tmp.next = Node(val, tmp.next)

    def reverse(self):
        tmp = None
        cur = self.head
        while cur:
            k = cur.next
            cur.next = tmp
            tmp = cur
            cur = k
        self.head = tmp

ll = LinkedList()
ll.from_list([1, 2, 3, 4])
ll.reverse()
# ll.insert_with_dummy(9, 5)
ll.print_ll()

# print(ll.length())
# print(ll.length_fast_slow())
# middle_node = ll.middle_node()
# print(middle_node)
# print(int('101', 2))













