# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        # dummy = ListNode()
        # curr = dummy

        # carry = 0
        # while l1 or l2 or carry:
        #     v1 = l1.val if l1 else 0 
        #     v2 = l2.val if l2 else 0

        #     res = v1 + v2 + carry
        #     carry = res // 10
        #     res = res % 10
            
        #     curr.next = ListNode(res)
        #     curr = curr.next
        #     l1 = l1.next if l1 else None
        #     l2 = l2.next if l2 else None

        # return dummy.next


        multiplier = 1

        l1_num = 0
        while l1:
            l1_num += l1.val * multiplier
            l1 = l1.next
            multiplier *= 10

        multiplier = 1
        l2_num = 0
        while l2:
            l2_num += l2.val * multiplier
            l2 = l2.next
            multiplier *= 10            

        total = l1_num + l2_num

        dummy = ListNode()
        curr = dummy
        while True:
            total, digit = divmod(total, 10)
            curr.next = ListNode(digit)
            curr = curr.next
            if total == 0:  # stop after the last digit; this also handles total == 0
                break

        return dummy.next

        