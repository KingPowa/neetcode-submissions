class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        memory = [defaultdict(int) for _ in range(n+1)]
        memory[0][0] = 1

        for i in range(n): 
            for total, counts in memory[i].items():
                coin = coins[i]
                total_coins = 0
                while total + total_coins <= amount:
                    memory[i+1][total + total_coins] += counts
                    total_coins += coin
        return memory[n][amount]
        