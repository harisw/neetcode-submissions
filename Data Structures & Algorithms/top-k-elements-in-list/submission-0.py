from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        n = len(nums)
        buckets = [[] for _ in range(n+1)]
        for c, freq in counts.items():
            buckets[freq].append(c)
        result = []
        for c in range(len(buckets)-1, 0, -1):
            for el in buckets[c]:
                result.append(el)
            if len(result) == k:
                return result
        return result