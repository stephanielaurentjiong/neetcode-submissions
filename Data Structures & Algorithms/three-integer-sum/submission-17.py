class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_num = sorted(nums)
        result = []
        
        for i in range(len(sorted_num)):
            # Skip duplicate elements for `i` to avoid duplicate triplets
            if i > 0 and sorted_num[i] == sorted_num[i - 1]:
                continue
                
            i_pt = sorted_num[i]
            j = i + 1
            k = len(sorted_num) - 1
            
            while j < k:
                j_pt = sorted_num[j]
                k_pt = sorted_num[k]
                
                total = i_pt + j_pt + k_pt 
     
                if total == 0:
                    result.append([i_pt, j_pt, k_pt])
                    
                    # 1. Move pointers inward past duplicates AFTER finding a match
                    while j < k and sorted_num[j] == sorted_num[j + 1]:
                        j += 1
                    while j < k and sorted_num[k] == sorted_num[k - 1]:
                        k -= 1
                        
                    # 2. Take one final step to move to new unique numbers
                    j += 1
                    k -= 1
                    
                elif total < 0:
                    j += 1
                else:
                    k -= 1
        
        return result