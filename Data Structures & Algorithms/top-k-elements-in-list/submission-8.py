class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Plan:
            # Bucket sort: arrays of length len(nums), where each index represents the frequency
            # For each index, place the elements into that bucket
            # Iterate from highest frequency to lowest
        
        counts = Counter(nums) #O(n); O(n)

        n = len(nums)
        buckets = [[] for _ in range(n + 1)] #O(n); O(n)
        

        for element, freq in counts.items(): #O(n); O(n)
            buckets[freq].append(element)

        result = []
        for bucket in reversed(buckets):
            for num in bucket:
                result.append(num)

                if len(result) == k:
                    return result
                
                
