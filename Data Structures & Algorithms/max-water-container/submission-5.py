class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        max_water = 0

        while i < j:
            #Find the bottleneck
            bottleneck = min(heights[i], heights[j])
            width = j - i

            wtr_amt = bottleneck * width
            max_water = max(wtr_amt, max_water)
            
            if heights[i] < heights[j] :
                i += 1
            elif heights[j] <= heights[i]:
                j -= 1

        return max_water

        
