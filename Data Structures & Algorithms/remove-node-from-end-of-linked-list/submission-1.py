# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        temp = head
        count = 0
        while(temp):
            count += 1
            temp=temp.next
        
        our_element = count - n

        dummy = ListNode(0, head)
        curr = dummy

        i = 0
        while curr:
            if i == our_element:
                curr.next = curr.next.next
                break
            i += 1
            curr = curr.next
        return dummy.next


# Solution
# We have to remove n'th element from the end of the list
# Initial idea is to find length of nodes and then count until we are at this specifc one and replace the head