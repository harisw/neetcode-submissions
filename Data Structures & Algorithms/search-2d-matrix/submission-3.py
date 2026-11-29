class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Find row
        lo, hi = 0, len(matrix)-1
        m, n = len(matrix), len(matrix[0])
        rowX = 0
        while lo <= hi:
            mid = lo + (hi - lo) // 2

            head = matrix[mid][0]
            tail = matrix[mid][n-1]

            if head <= target <= tail:
                rowX = mid
                break

            if head < target:
                lo = mid + 1
            elif head > target:
                hi = mid - 1
            else:
                return True

        row = matrix[rowX]
        lo, hi = 0, len(row)-1
        while lo <= hi:
            mid = lo + (hi - lo) // 2

            head = row[mid]
            if head < target:
                lo = mid + 1
            elif head > target:
                hi = mid - 1
            else:
                return True
        return False