class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        res_set = set()

        for num in nums:
            if num in res_set:
                return num
            res_set.add(num)        


# Solution
# Let's start with brute-force solution