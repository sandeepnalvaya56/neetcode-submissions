class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n=len(heights)
        j=n-1
        max_volume=0
        i=0
        while i<j:
            volume = min(heights[i], heights[j])*(j-i)
            max_volume = max(max_volume, volume)
            if heights[i] <= heights[j]:
                i+=1
            else:
                j-=1
        return max_volume


                    
