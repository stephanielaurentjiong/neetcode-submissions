class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_rect = 0
        n = len(heights)
        for i in range(n + 1):

            # Get the current bar's height
            h = heights[i] if i < n else 0

            # If the current height is shorter than all previous heights
            while stack and h < heights[stack[-1]]:
                # Then, this bar is the bottleneck

                # Let's do the calculation
                # 1. Get the right bar by popping the stack
                # 2. Recursively, get the right bar and calculate the width. Find the max rect.

                # Pop the stack for the right bar
                top = stack.pop()
                # Get the left bar
                if stack:
                    left = stack[-1]
                else:
                    left = -1

                # Calculate the width
                width = i - left - 1

                # Calculate the rectangle and find the max
                max_rect = max(max_rect, heights[top] * width)

            stack.append(i)
    
        return max_rect
