class Solution:
    def trap(self, height: List[int]) -> int:
        
        total_water = 0
        i = 0
        j = len(height) - 1

        left_max = height[i]
        right_max = height[j]

        while i < j:
            # Check which is the bottleneck side
            # left_max = min(left_max, right_max)
            if left_max < right_max:
                i += 1

                # Update the highest wall in the left side according to this poisition. This will be used in the if else statement to find either the left or the right wall that is the bottleneck.
                left_max = max(left_max, height[i])

                # calculate most rain trapped
                total_water += left_max - height[i]
               
                
            # Check which is the bottleneck side
            # right_max <= left_max
            # right_max = min(left_max, right_max)
            else:
                j -= 1
                # Update the highest wall in the right side according to this poisition
                right_max = max(right_max, height[j])

                # calculate most rain trapped
                total_water += right_max - height[j]


        
        return total_water

         # 1. Track bottleneck left and right
        # 2. Track highest wall from left
        # 3. Track highest wall from right
        # 4. Track most rain trapped 
        # 5. Track whether left wall or right wall is smaller. Shorter wall, move the pointer.




        

