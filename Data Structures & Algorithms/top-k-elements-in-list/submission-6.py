from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Assuming it is not sorted
        # Assuming that the input always has an element

        # Plan:
            # Dictionary {Frequency: element} O(n); O(n)
            # Sort by frequency descending order
            # Return the top k record by looping over k times
        
        frequency = Counter(nums)
        
        result = []

        for element, frequency in frequency.most_common(k):
            result.append(element)

        return result
            

        



