class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        n = len(nums)
        for i in range(n):
            key = target - nums[i]
            if key not in seen:
                seen[nums[i]] = i
            else:
                return [seen[key], i]

