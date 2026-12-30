class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1Arr = 26 * [0]
        s2Arr = 26 * [0]
        
        # count characters in initial window
        for i in range(len(s1)):
            s1Arr[ord(s1[i]) - ord("a")] += 1
            s2Arr[ord(s2[i]) - ord("a")] += 1
        
        # sliding window
        l = 0
        for r in range(len(s1), len(s2)):
            if s1Arr == s2Arr:
                return True

            s2Arr[ord(s2[l]) - ord("a")] -= 1
            l += 1
            s2Arr[ord(s2[r]) - ord("a")] += 1

        return s1Arr == s2Arr


