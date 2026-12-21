class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # try swapping - not the best because of parallel list
        n = []
        num = 0
        for i in range(len(nums)):
            if nums[i] == val: n.append(i)
            else:
                num += 1
                if len(n) != 0:
                    temp = n.pop(0)
                    nums[temp], nums[i] = nums[i], nums[temp]
                    n.append(i)
        return num
