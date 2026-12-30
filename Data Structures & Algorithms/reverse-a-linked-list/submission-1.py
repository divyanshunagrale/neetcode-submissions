# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = None
        while curr is not None:
            # if prev is None:
            #     prev = curr
            #     curr = curr.next
            #     prev.next = None
            # else:
                next = curr.next
                curr.next = prev
                prev = curr
                curr = next
        return prev

# Start
# 0 <-> 1 -> 2 -> 3 
# prev None
# curr 0
# next uninstantiated

# 0 -> 1 -> 2 -> 3 
# prev 0
# curr 1
# next uninstantiated

# 0 <- 1  2 -> 3 
# prev 1
# curr 2
# next 2

# 0 <- 1 <- 2  3 
# prev 2
# curr 3
# next 3

# 0 <- 1 <- 2 <- 3 
# prev 3
# curr None
# next None

# Break while
# return prev