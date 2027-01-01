class Solution:
    def trap(self, height: List[int]) -> int:
        max_height = -1
        for i in range(len(height)):
            if height[i] > max_height:
                max_height = height[i]
                max_height_index = i
        # split the arrays into two halves
        # first half
        left_max=0
        right_max=height[max_height_index]
        i=0
        j=max_height_index
        volume=0
        for i in range(i,j):
            if height[i] < left_max:
                volume+=(left_max - height[i])
            else:
                left_max = height[i]
        #return volume
    
        # second half
        right_max=0
        left_max=height[max_height_index]
        i=-1
        j=-1*(len(height)-max_height_index)
        for i in range(i,j,-1):
            if height[i] < right_max:
                volume+=(right_max - height[i])
            else:
                right_max = height[i]
        return volume
