class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        min_k = r


        while l <= r:
            curr_k = (l + r) // 2
            hours = 0
            hours = sum(math.ceil(pile / curr_k) for pile in piles)
            if hours <= h:
                min_k = curr_k
                r = curr_k - 1
            else: 
                l = curr_k + 1
        
        return min_k
                
# Solution:
# We need to find the lowest k number that is banas-per-hour rate. We cannot exceed h hours to eat all bananas. 
# Solution is to use binarchy search for finding this k. Minimum is 1 and maximum is always the max amount of bananas in a pile.
# With that we can have potential k and then count how many hours are needed to eat all bananas. if it's more than h, then we skip this k and increase l, but if it's fine, then we can add this as a potential solution and then decrease r

            
                