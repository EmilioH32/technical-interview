class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        nextNum = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i], nums[nextNum] = nums[nextNum], nums[i]
                nextNum += 1
        