class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checks = set()
        for v in nums:
            if v in checks:
                return True
            else:
                checks.add(v)
        return False