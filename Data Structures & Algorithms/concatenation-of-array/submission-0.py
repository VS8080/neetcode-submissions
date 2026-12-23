class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # Just extend
        nums.extend(nums)
        return nums
        