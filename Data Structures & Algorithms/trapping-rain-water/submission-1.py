class Solution:
    def trap(self, height: List[int]) -> int:
        # [0,1,2,3,4,5,6,7,8,9]

        # [0,2,0,3,1,0,1,3,2,1]
        #        i
        #          j
        
        # left_max = 0 2
        # right_max = 0 1 2 3
        # total_water = 0 2 4 7 9

        left_max = 0
        right_max = 0 
        total_water = 0
        i = 0
        j = len(height) - 1

        while i < j:
            # Check which is the bottleneck side
            if height[i] < height[j]:
                # Track the highest wall from the left
                left_max = max(left_max, height[i])
                # calculate most rain trapped
                total_water += left_max - height[i]
                i += 1
            # Check which is the bottleneck side
            elif height[j] <= height[i]:
                right_max = max(right_max, height[j])
                total_water += right_max - height[j]
                j -= 1
        
        return total_water

         # 1. Track bottleneck left and right
        # 2. Track highest wall from left
        # 3. Track highest wall from right
        # 4. Track most rain trapped 
        # 5. Track whether left wall or right wall is smaller. Shorter wall, move the pointer.




        

