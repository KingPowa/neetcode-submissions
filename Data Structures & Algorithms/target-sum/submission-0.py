class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memory = {}

        def computeSum(ctarget, i, positive=True):
            if (ctarget, i, positive) in memory:
                return memory[(ctarget, i, positive)]

            num = nums[i] * (-1 if positive else 1)
            if i == len(nums) - 1:
                res = 1 if num == ctarget else 0
                return res

            pos = computeSum(ctarget - num, i+1, positive=True)
            neg = computeSum(ctarget - num, i+1, positive=False)
            memory[(ctarget-num, i+1, True)] = pos
            memory[(ctarget-num, i+1, False)] = neg
            return pos + neg

        return computeSum(target, 0, True) + computeSum(target, 0, False)
            

        
            
            