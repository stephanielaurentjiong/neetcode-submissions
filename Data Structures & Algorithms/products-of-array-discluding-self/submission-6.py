class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Plan:
            #  Create suffix array where the value at that index is the product of everything from that (index - 1) and to the left
            # Create a prefix array where the value at that index is the product of everything from that (index + 1) and to the right
        
        # [1,2,4,6]
        # prefix =[1, 1, 2, 8]
        # total_multiply = 2
        prefix = []

        total_multiply = 1

        for i in range(len(nums)):
            prefix.append(total_multiply)
            total_multiply *= nums[i]


        suffix = [1] * len(nums)

        total_multiply_left = 1

        for i in range(len(nums) -1, -1, -1) :
            suffix[i] = total_multiply_left
            total_multiply_left *= nums[i]
            # [1, 6]
            # [1,2,4,6]
            # [48, 24, 6,1]

        # print(prefix)
        # print(suffix)

        result = []

        for i in range(len(nums)):
            result.append(prefix[i] * suffix[i])


        return result

        


        