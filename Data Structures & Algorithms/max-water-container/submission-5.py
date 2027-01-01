class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # start from either ends
        # move the part which is current bottleneck to fish for higher poles
        # keep track of water till that point - max total
        j = len(heights)-1
        i=0
        max_Water=0
        while i<j:
            water=min(heights[i], heights[j])*(j-i)
            max_Water = max(max_Water, water)
            if heights[i]<=heights[j]:
                i+=1
            else:
                j-=1
        return max_Water
        

