class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        memory = defaultdict(int)
        memory[0] = 1

        for i in range(n): 
            new_memory = defaultdict(int)
            for total, counts in memory.items():
                coin = coins[i]
                total_coins = 0
                while total + total_coins <= amount:
                    new_memory[total + total_coins] += counts
                    total_coins += coin
            memory = new_memory
        return memory[amount]
        