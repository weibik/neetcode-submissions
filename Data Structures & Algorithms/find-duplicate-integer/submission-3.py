class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = 0, 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        slow_2 = 0

        while True:
            slow = nums[slow]
            slow_2 = nums[slow_2]
            if slow == slow_2:
                return slow

        # res_set = set()

        # for num in nums:
        #     if num in res_set:
        #         return num
        #     res_set.add(num)        


# Solution
# Let's start with brute-force solution
# We can just go throuth the set of values and wait until we have a duplicate, but it actually uses O(n) memory instead of O(1)
# Actual solution turned out to be Floyd's algorithm, but it is one of the hardest issues that I've seen