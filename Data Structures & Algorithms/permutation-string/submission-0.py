from collections import Counter, defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        frequency = Counter(s1)
        current = defaultdict(int)
        l = 0

        for r in range(len(s2)):
            current[s2[r]] += 1
            
            while current[s2[r]] > frequency[s2[r]]:
                current[s2[l]] -= 1
                l += 1

            if (r - l + 1) == len(s1):
                return True

        return False