class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checks = {}
        for v in nums:
            if str(v) in checks:
                return True
            else:
                checks[str(v)] = True
        return False