Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> # Definition for singly-linked list.
... # class ListNode(object):
... #     def __init__(self, val=0, next=None):
... #         self.val = val
... #         self.next = next
... class Solution(object):
...     def addTwoNumbers(self, l1, l2):
...         """
...         :type l1: Optional[ListNode]
...         :type l2: Optional[ListNode]
...         :rtype: Optional[ListNode]
...         """
...         dummy_head=ListNode(0)
...         curr=dummy_head
...         carry=0
...         while l1 or l2 or carry:
...             v1=l1.val if l1 else 0
...             v2=l2.val if l2 else 0
... 
...             carry,sum_val=divmod(v1+v2+carry,10)
...             curr.next=ListNode(sum_val)
...             curr=curr.next
... 
...             l1=l1.next if l1 else None
...             l2=l2.next if l2 else None
... 
...         return dummy_head.next
... 
