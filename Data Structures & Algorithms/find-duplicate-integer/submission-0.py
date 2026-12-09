class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        nums = sorted(nums)
        prev_num = nums[0]
        for i in range(1,len(nums)):
            if prev_num == nums[i]:
                return prev_num
            prev_num = nums[i]
        return -1