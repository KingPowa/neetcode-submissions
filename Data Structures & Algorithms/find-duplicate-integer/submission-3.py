class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        tart, hare = 0, 0
        while True:
            tart = nums[tart]
            hare = nums[nums[hare]]
            if tart == hare: 
                break
        haretart = 0
        while True:
            tart = nums[tart]
            haretart = nums[haretart]
            if tart == haretart:
                return tart
            