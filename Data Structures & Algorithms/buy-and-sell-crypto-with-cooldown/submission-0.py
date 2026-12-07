class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp_coin = [None] * n
        dp_nocoin = [[None, None] for _ in range(n)]
        dp_coin[0] = -prices[0]
        dp_nocoin[0] = [0, -float("inf")]

        for i in range(1, n):
            dp_coin[i] = max(dp_nocoin[i-1][0]-prices[i], dp_coin[i-1])
            dp_nocoin[i][0] = max(dp_nocoin[i-1][0], dp_nocoin[i-1][1])
            dp_nocoin[i][1] = dp_coin[i-1]+prices[i]
        
        return max(dp_nocoin[n-1])