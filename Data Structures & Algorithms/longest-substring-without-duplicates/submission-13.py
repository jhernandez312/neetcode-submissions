class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        maxSubS = 0
        currSet = set()

        for r in range(len(s)):
            while s[r] in currSet:
                currSet.remove(s[l])
                l += 1
            currSet.add(s[r])
            maxSubS = max(maxSubS, len(currSet)) # can also do r - l + 1

        return maxSubS