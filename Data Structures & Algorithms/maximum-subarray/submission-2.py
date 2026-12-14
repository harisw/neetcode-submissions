class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        largestSum = curSum = nums[0]
        for x in nums[1:]:

            curSum = max(x, curSum+x)
            largestSum = max(curSum, largestSum)
        return largestSum