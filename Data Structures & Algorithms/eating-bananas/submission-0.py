class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)

        while left < right: # We don't use <= because we want to stop when exactly at left == right. If <=, then wen left == right, will go to another iteration.
            mid = (left + right) // 2

            hours = 0 

            for pile in piles:
                hours += (pile + mid - 1) // mid
            
            if hours <= h:
                right = mid 
            else:
                left = mid + 1
        
        return left
            

