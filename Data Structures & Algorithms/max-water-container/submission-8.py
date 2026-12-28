class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        l = 0
        r = len(heights) - 1


        while l < r:
            area = (r - l) * min(heights[l], heights[r])
            res = max(area, res)

            if heights[l] < heights[r]:
                l += 1
            elif heights[r] <= heights[l]:
                # if both heights are the same, shift right inward
                r -= 1
        return res