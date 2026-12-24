class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        result = 0
        for num in numset:
            if num-1 in numset:
                continue
            counter = 0
            current = num
            while current in numset:
                counter+= 1
                current+=1
            result = max(result, counter)
        return result

            
            

