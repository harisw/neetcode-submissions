class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        pending = []
        result = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            while pending and temperatures[pending[-1]] < t:
                j = pending.pop()
                result[j] = i - j  
            pending.append(i)
        return result