# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False

# Solution
# here essentialy we could just create a hashset with Nodes (not values, but Nodes because values could duplicated, but Nodes not) and then collect them until we either hit None or we hit the same val as in hashSet. It would take additional memory.
# Better solution is to use 'the Tortoise and Hare algorithm' which is basically slow and fast pointer. If there is a cycle they will eventually match up.