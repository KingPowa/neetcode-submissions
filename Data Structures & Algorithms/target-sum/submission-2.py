from typing import List


class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        gap = target + sum(nums)  # Distance from the all-negative total.
        if gap < 0 or gap % 2:
            return 0

        memory = {}

        def computeSum(remaining, index):
            if index == len(nums):
                return int(remaining == 0)

            state = (remaining, index)
            if state in memory:
                return memory[state]

            number = nums[index]
            with_plus = computeSum(remaining - number, index + 1)
            with_minus = computeSum(remaining, index + 1)

            memory[state] = with_plus + with_minus
            return memory[state]

        return computeSum(gap // 2, 0)