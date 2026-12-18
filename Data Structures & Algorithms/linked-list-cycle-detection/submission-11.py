# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head

        while slow and fast:
            slow = slow.next
            if fast.next is None:
                return False
            fast = fast.next.next

            if slow == fast:
                return True

        return False

            # if head.next == None or head.next.next == None:
            #     return False
            # print(fast.val)
            # slow = slow.next
            # fast = fast.next.next
            # head = head.next

            # if slow == fast:
            #     return True

        return False

        # hashSet = set()


        # while head:
        #     if head.next == None:
        #         return False
        #     if head in hashSet:
        #         return True
        #     hashSet.add(head)
        #     head = head.next
        # return False