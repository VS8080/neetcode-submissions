class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        if len(nums) == 1: return nums[0]
        start = 0
        while start < len(nums) and nums[start] != 1:
            start += 1
        end = start
        best = 0
        while end < len(nums):
            if nums[end] == 1:
                if (end - start + 1) > best:
                    best = end - start + 1
            else: start = end + 1
            end += 1
        return best
