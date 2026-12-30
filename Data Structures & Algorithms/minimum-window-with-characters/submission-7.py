class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        res = [-1, -1]
        maxWin = float("inf")
        countT = {}
        currWin = {}

        for c in t:
            countT[c] = countT.get(c, 0) + 1

        have, need = 0, len(countT)
        l = 0
        for r in range(len(s)):
            c = s[r]
            currWin[c] = currWin.get(c, 0) + 1

            if c in countT and currWin[c] == countT[c]:
                have += 1
            
            while have == need:
                if (r - l + 1) < maxWin:
                    res = [l, r]
                    maxWin = r - l + 1
                    
                currWin[s[l]] -= 1
                if s[l] in countT and currWin[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1
        l, r = res
        return s[l:r+1] if maxWin != float("inf") else ""