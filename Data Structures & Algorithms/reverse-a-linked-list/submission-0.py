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
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp 
        return prev

    # Solution
    # 1 -> 2 -> 3 -> None
    #1: temp is 2, next is prev (None as default), prev = 1 and curr becomes 2
    #2: temp is 3, next is prev (1), prev becomes 2 and curr becomes 3
    #3: temp is None, next is 2, prev is 3 and curr is None
