class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "": 
            return ""

        frequency = Counter(t)
        window = defaultdict(int)
        l = 0

        have, need = 0, len(frequency)
        res, res_len = [-1, -1], float("infinity")

        for r in range(len(s)):
            c = s[r]
            window[c] += 1

            if c in frequency and window[c] == frequency[c]:
                have += 1

            while have == need:
                if (r - l + 1) < res_len:
                    res = [l, r]
                    res_len = (r - l + 1)
                
                window[s[l]] -= 1
                if s[l] in frequency and window[s[l]] < frequency[s[l]]:
                    have -= 1
                
                l += 1
        l, r = res
        return s[l:r+1] if res_len != float("infinity") else ""