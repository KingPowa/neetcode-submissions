class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        memory = dict()
        for i in range(len(nums)):
            if nums[i] in memory:
                return [memory[nums[i]], i]
            memory[target - nums[i]] = i