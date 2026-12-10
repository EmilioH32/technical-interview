class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            if nums[i] not in seen:
                seen.update({target - nums[i] : i})
            else:
                return [seen.get(nums[i]), i]