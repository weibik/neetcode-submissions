# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        curr = dummy
        
        slow, fast = dummy, dummy

        for i in range(n):
            fast = fast.next


        while fast.next != None:
            slow = slow.next
            fast = fast.next
        
        slow.next = slow.next.next

        return dummy.next

# Solutio #2
# New idea is to use slow and fast pointers. We start with both of them at dummy and then move the fast pointer via n nodes. After that we move both nodes one by one until fast reaches the end. It means that next node of slow is the correct node to remove, so we can just remove it and return dummy.

        # temp = head
        # count = 0
        # while(temp):
        #     count += 1
        #     temp=temp.next
        
        # our_element = count - n

        # dummy = ListNode(0, head)
        # curr = dummy

        # i = 0
        # while curr:
        #     if i == our_element:
        #         curr.next = curr.next.next
        #         break
        #     i += 1
        #     curr = curr.next
        # return dummy.next


# Solution
# We have to remove n'th element from the end of the list
# Initial idea is to find length of nodes and then count until we are at this specifc one and replace the head