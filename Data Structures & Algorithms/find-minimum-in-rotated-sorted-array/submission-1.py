class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        min_value = float("infinity")

        while l <= r:
            m = (l + r) // 2
            curr = nums[m]
            if curr > nums[r]:
                l = m + 1
                continue

            if curr <= min_value:
                min_value = curr
                r = m - 1
            else:
                l = m + 1

        return min_value

# Solution
# We have a sorted list that was rotated between 1 to len(nums) times. Our goal is to find a minimum value in it
# My intial idea is to use binary search to look for the lowest num
# The issue is that lower numbers are not always on the left. Due to that normal binary search will not always find the best solution.