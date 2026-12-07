class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memory = defaultdict(int)
        memory[0] = 1

        for coin in coins:
            new_memory = defaultdict(int)

            for total in range(amount + 1):
                new_memory[total] = memory.get(total, 0)
                if total >= coin:
                    new_memory[total] += new_memory[total - coin]

            memory = new_memory

        return memory[amount]