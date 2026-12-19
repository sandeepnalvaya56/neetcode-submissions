class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # left product, right product
        # find products of each element left of that number
        # find products of each elements left of that number
        all_lefts = [1]
        n=len(nums)
        result=[1]*n


        left_product = 1 # assuming all products till first number are 1. You have to skip the first number too
        for i in range(n):
            result[i] = left_product
            left_product = left_product*nums[i]
        # nums=[2,4,5,6]
        # left products would be [1, 2, 8, 40]
        # right products would be [120,30,6,1]
        # result = [120,60,48,40]
        right_product = 1
        for j in range(n-1,-1,-1):
            result[j]*=right_product
            right_product*=nums[j] #

        return result
        
