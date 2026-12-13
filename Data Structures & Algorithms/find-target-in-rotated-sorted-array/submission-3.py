class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1


        while l <= r:
            m = (l + r) // 2
            curr = nums[m]
            print(f"l {l}, r {r}, m {m}, curr {curr}")

            if curr == target:
                return m

            if curr > target and curr > nums[r] and target < nums[l]:
                l = m + 1
            elif curr < target and curr < nums[l] and target > nums[r]:
                r = m - 1
            elif curr < target:
                l = m + 1
            else:
                r = m - 1


        return -1