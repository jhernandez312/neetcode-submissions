class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]

        for num in nums:
            subsets = []

            for sub in res:
                subsets.append(sub + [num])
            
            res.extend(subsets)
        return res