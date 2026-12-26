class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # what if - for each element - our target becomes 0-element
        # then we keep finding all the elements that can add upto target - basically run two sum for each number
        n=len(nums)
        result=set()
        for i in range(n-2):
            seen=set() # because we want the number itself
            target=-1*nums[i] # what should the sum return
            for j in range(i+1, n):
                output=target-nums[j]
                if output in seen:
                    result.add(tuple(sorted([nums[i], output, nums[j]])))
                else:
                    seen.add(nums[j])
        return [list(x) for x in result]




