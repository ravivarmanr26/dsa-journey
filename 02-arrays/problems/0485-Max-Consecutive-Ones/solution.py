class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        maxcons = 0
        current = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                current +=1
                maxcons = max(current, maxcons)
            else :
                current = 0
        return maxcons