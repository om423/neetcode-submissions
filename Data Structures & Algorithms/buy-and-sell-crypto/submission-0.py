class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        curr = prices[0]
        for i in range(1, len(prices)):
            if curr > prices[i]:
                curr = prices[i]
            else:
                best = max(best, prices[i] - curr)
        return best