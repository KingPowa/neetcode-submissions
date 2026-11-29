class Solution:
    def rob(self, nums: List[int]) -> int:
        bounty = [[0, nums[-1]] for _ in range(len(nums))]
        for i in range(len(nums)-2, -1, -1):
            bounty[i][0] = max(bounty[i+1][0], bounty[i+1][1])
            bounty[i][1] = nums[i] + bounty[i+1][0]
        return max(bounty[0][0], bounty[0][1])
