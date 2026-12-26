class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # we build a dictionary of elements with their value and index as key value pair as we pass them
        # we look for target - numbers[i] in the dictionary - if not found - we go forward
        seen = {numbers[0]:0}
        n=len(numbers)
        for i in range(1,n):
            diff=target-numbers[i]
            if diff in seen:
                return([seen[diff]+1,i+1])
            else:
                seen[numbers[i]] = i
            
                

