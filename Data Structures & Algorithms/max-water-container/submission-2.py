class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        i = 0
        j = len(heights)-1
        while(i < j):
            n1 = heights[i]
            n2 = heights[j]
            w = (j - i)
            cap = min(n1, n2) * w
            res = max(res, cap)
            if n1 < n2:
                i += 1
            elif n1 > n2:
                j -= 1
            else:
                j -= 1
                i += 1
            
        return res