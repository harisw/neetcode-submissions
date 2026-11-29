class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashDict = {}
        for i, firstN in enumerate(nums):
            j = hashDict.get(firstN)
            if j is not None:
                return [j, i]
            
            remainder = target - firstN
            hashDict[remainder] = i