class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        ans = nums[r]

        while l <= r:
            m = (l + r) // 2
            # unrotated part of the array
            if nums[r] >= nums[l]:
                return min(ans, nums[l])
            
            ans = min(ans, nums[m])
            # rotated part of the array
            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m - 1
        return ans
