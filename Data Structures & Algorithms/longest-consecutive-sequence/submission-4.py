class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        start = 0
        length = 0
        bestLen = 0
        for num in nums:
            # If a number in the middle of a chain, the condition skip
            if num - 1 not in numSet:
                start = num
                length = 0
                while True :
                    if start in numSet:
                        length += 1
                        bestLen = max(length, bestLen)
                        start += 1
                    else:
                        break
        
        return bestLen


            


        