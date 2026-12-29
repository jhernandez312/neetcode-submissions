class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        maxWin = 0
        l = 0

        for r in range(len(s)):
            count[s[r]] = count.get(s[r], 0) + 1


            while (r - l + 1) - max(count.values()) > k:
                count[s[l]] = count.get(s[l], 0) - 1 # will this ever go less than 0?
                l += 1
            maxWin = max(r-l+1, maxWin)
            
        return maxWin