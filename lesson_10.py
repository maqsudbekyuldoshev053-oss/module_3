class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


a1 =  ListNode(1)
a2 =  ListNode(2)

c1 = ListNode(3)
c2 = ListNode(4)
c3 = ListNode(5)

b1 = ListNode(6)
b2 = ListNode(7)
b3 = ListNode(8)

a1.next = a2
a2.next = c1

c1.next = c2
c2.next = c3

b1.next = b2
b2.next = b3
b3.next = c1

s = set()

head_a = a1
head_b = b1

tmp = head_a
while tmp:
    s.add(tmp)
    tmp = tmp.next
tmp = head_b
while tmp:
    if tmp in s:
        print("Topildi")
        break
    tmp = tmp.next






























