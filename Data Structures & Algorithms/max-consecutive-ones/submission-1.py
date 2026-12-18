class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        curCount = 0
        maxCount = 0
        
        for i in range(len(nums)):
            if nums[i] == 1:
                curCount += 1
                maxCount = max(curCount, maxCount)
            else:
                curCount = 0
        
        return maxCount
