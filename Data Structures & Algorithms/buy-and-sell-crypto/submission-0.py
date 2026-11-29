class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cheapest = 99999
        maxProfit = 0
        for n in prices:
            cheapest = min(cheapest, n)
            maxProfit = max(maxProfit, n-cheapest)
        return maxProfit