from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        n = len(nums)
        heap = []
        for c, freq in counts.items():
            heapq.heappush(heap, (freq, c))
            if len(heap) > k:
                heapq.heappop(heap)
        return [c for _, c in heap]