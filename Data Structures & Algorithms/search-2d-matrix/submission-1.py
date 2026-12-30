class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top = 0
        bottom = len(matrix) - 1

        # modified bin search. Want to return largest element that is <= target
        while top <= bottom:
            m = (top + bottom) //2
            if matrix[m][0] > target:
                bottom = m - 1
            else:
                top = m + 1 # can also add another condition where m == target return and that avoids extra work
        if bottom < 0:
            return False
        
        row = matrix[bottom]
        l, r = 0, len(row) - 1
        while l <= r:
            m = (l+r)//2
            if row[m] > target:
                r = m - 1
            elif row[m] < target:
                l = m + 1
            else:
                return True
        return False
        