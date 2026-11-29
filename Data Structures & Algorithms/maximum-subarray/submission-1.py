class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = -float("inf")
        min_sub_array = None
        prefix = 0
        for num in nums:
            prefix += num
            if min_sub_array is None:
                min_sub_array = prefix
                max_sum = prefix
            elif prefix - min_sub_array > max_sum:
                max_sum = prefix - min_sub_array
            if prefix > max_sum:
                max_sum = prefix
            if prefix < min_sub_array:
                min_sub_array = prefix
        return max_sum
