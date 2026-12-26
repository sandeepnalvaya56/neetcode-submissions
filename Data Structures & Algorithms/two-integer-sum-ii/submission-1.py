class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # we build a dictionary of elements with their value and index as key value pair as we pass them
        # we look for target - numbers[i] in the dictionary - if not found - we go forward
        # 1-indexed means index start from 1 instead of 2
        seen = {numbers[0]:0}
        n=len(numbers)
        for i in range(1,n):
            diff=target-numbers[i]
            if diff in seen:
                return([seen[diff]+1,i+1]) #+1 for 1 indexed, seen[diff] first because its will have lower index since its already present in the dictionary
            else:
                seen[numbers[i]] = i
            
                

