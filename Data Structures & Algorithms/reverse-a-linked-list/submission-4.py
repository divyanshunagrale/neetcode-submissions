# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head
        while curr:
            next = curr.next
            curr.next = prev
            prev, curr = curr, next
        return prev





'''
[null<-0<-1<-2<-3,null]

prev = null
curr = 0
next = curr.next = 1
curr.next = prev = null
prev, curr = curr, next = 0, 1

prev = 0
curr = 1
next = curr.next = 2
curr.next = prev = 0
prev, curr = curr, next = 1, 2

prev = 1
curr = 2
next = curr.next = 3
curr.next = prev = 1
prev, curr = curr, next = 2, 3

prev = 2
curr = 3
next = curr.next = null
curr.next = prev = 2
prev, curr = curr, next = 3, null
'''