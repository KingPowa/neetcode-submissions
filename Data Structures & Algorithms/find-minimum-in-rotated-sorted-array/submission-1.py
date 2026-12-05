[3,1,2]


class Solution:
    def findMin(self, nums: List[int]) -> int:
        start, end = 0, len(nums) - 1
        while end != start:
            middle = (end - start + 1) // 2 + start
            if nums[middle] == nums[end]:
                return nums[end] if nums[end-1] > nums[end] else nums[end-1]
            elif nums[middle] < nums[end]:
                end = middle
            elif nums[middle] > nums[end]:
                start = middle + 1
        return nums[end]

            
        

                
