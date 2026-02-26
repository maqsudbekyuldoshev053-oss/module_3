class Node:
    def __init__(self, next=None, value: str | int = 0):
        self.next = next
        self.value = value

a = Node(value=3)
b = Node(value=7)
c = Node(value=5)
d = Node(value=12)

a.next = b
b.next = c
c.next = d


class Node:
    def __init__(self, next=None, value: str | int = 0):
        self.next = next
        self.value = value

a = Node(value='A')
b = Node(value='B')
c = Node(value='C')
d = Node(value='D')

a.next = b
b.next = c
c.next = d
d.next = a
head = a



class Node:

    def __init__(self, next=None, value: str | int = 0):
        self.next = next
        self.value = value

a = Node(value=5)
b = Node(value=10)
c = Node(value=15)
d = Node(value=20)

a.next = b
b.next = c
c.next = d
head = a


class Node:
    def __init__(self, prev = None, next=None, value: str | int = 0):
        self.next = next
        self.prev = prev
        self.value = value

a = Node(value=5)
b = Node(value=10)
c = Node(value=15)
d = Node(value=20)

a.next = b

b.next = c
b.prev = a

c.next = d
c.prev = b

d.prev = c
head = a

class Node:
    def __init__(self, next=None, value: str | int = 0):
        self.next = next
        self.value = value

a = Node(value=5)
b = Node(value=10)
c = Node(value=15)
d = Node(value=20)

a.next = b
b.next = c
c.next = d
d.next = a
head = a






class Node:
    def __init__(self, next=None, value: str | int = 0):
        self.next = next
        self.value = value

a = Node(value=5)
b = Node(value=7)
c = Node(value=3)
d = Node(value=4)

a.next = b
b.next = c
c.next = d
head = a


class Node:
    def __init__(self, prev = None, next=None, value: str | int = 0):
        self.next = next
        self.prev = prev
        self.value = value

a = Node(value=5)
b = Node(value=7)
c = Node(value=3)
d = Node(value=4)

a.next = b

b.next = c
b.prev = a

c.next = d


class Node:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next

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
        total = 0
        tmp = self.head
        while tmp:
            total += tmp.value
            tmp = tmp.next
        return total

    def min_value(self):
        tmp = self.head
        if self.head is None:
            raise ValueError('min() linked list is empty')
        min_val = tmp.value

        while tmp:
            if tmp.value < min_val:
                min_val = tmp.value
            tmp = tmp.next
        return min_val

    def max_value(self):
        tmp = self.head
        if self.head is None:
            raise ValueError('min() linked list is empty')
        max_val = tmp.value

        while tmp:
            if tmp.value > max_val:
                max_val = tmp.value
            tmp = tmp.next
        return max_val

    def find(self, val) -> int:
        tmp = self.head
        count = 0
        while tmp:
            if tmp.value == val:
             count += 1
        return -1

    def append_left(self, val: int)-> None:
        self.head = Node(val, self.head)

    def from_list(self, l: list) -> None:
        self.head = Node(l[0])
        tmp = self.head
        for i in l[1:]:
            new_node = Node(i)
            tmp.next = new_node
            tmp = tmp.next




ll = LinkedList()

ll.from_list([1,2,3,4])
ll.append_left(1)
ll.append(1)
ll.append(2)
ll.append(3)
ll.append(4)
print(ll.sum())
print(ll.min_value())
print(ll.max_value())
print(ll.length())
ll.print_ll()
"""
Homework
1. '123456' string ni for yoki while orqali int ga otkazish kerak
2. berilgan stringni palindrom ekanligini aniqlang (atta -> true, valijon -> false)
3. 2ta string ni merge qilish
val
python123

natija
vpaylthon123

4. listdagi ortadagi elementni toping
input: [1,2,3,4,5]
output: 3

input: [1,2,3,4,5,6]
output: 4

"""
# 1
class Node:
    def __init__(self, next=None, value: str | int = 0):
        self.next = next
        self.value = value

class LinkedList:
    def __init__(self):
        self.head = None

    def string_to_int(self, s: str) -> int:
        if not s:
            return 0

        self.head = Node(value=s[0])
        tmp = self.head
        for ch in s[1:]:
            tmp.next = Node(value=ch)
            tmp = tmp.next

        result = 0
        tmp = self.head
        while tmp:
            digit = ord(tmp.value) - ord('0')
            result = result * 10 + digit
            tmp = tmp.next
        return result

ll = LinkedList()

s = "123455"
r = ll.string_to_int(s)
print(r)
print(type(r))

# 2
class Node:
    def __init__(self, next=None, value: int | str = 0):
        self.next = next
        self.value = value

class LinkedList:
    def __init__(self):
        self.head = None

    def palindrome(self, s: str) -> bool:
        if not s:
            return False
        self.head = Node(value=s[0])
        tmp = self.head

        for i in s[1:]:
            tmp.next = Node(value=i)
            tmp = tmp.next

        s = []
        tmp = self.head
        while tmp:
            s.append(tmp.value)
            tmp = tmp.next

        return s == s[::-1]

ll = LinkedList()
s = "kattak"
print(ll.palindrome(s))


# 3
class Node:
    def __init__(self, next=None, value: str | int = 0):
        self.next = next
        self.value = value

class LinkedList:
    def __init__(self):
        self.head = None

    def merge_str(self, s1: str, s2: str) -> str:
        result = ""
        i = 0
        while i < len(s1) or i < len(s2):
            if i < len(s1):
                result += s1[i]
            if i < len(s2):
                result += s2[i]
            i += 1
        return result

ll = LinkedList()
s1 = "python"
s2 = "val"
print(ll.merge_str(s1, s2))



# 4
class Node:
    def __init__(self, next = None, value: str | int = 0):
        self.next = next
        self.value = value

class LinkedList:
    def __init__(self):
        self.head = None

    def list_middle(self, l: list) -> int:
        return l[len(l)//2]

ll = LinkedList()
l = [1,2,3,4,5]
print(ll.list_middle(l))

