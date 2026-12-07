class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l < r:
            mid = (l + r) // 2
            if nums[mid] == target:
                return mid

            # Figure out if the left of the mid is rotated
            # 1. If left < mid
                # 1a. Yes -> then target < nums[l] does not always means it is the right of side of mid
                # 1b. No. -> then left side is rotated
            # Figure out the target. How?
            # Compare the target with middle or the the sides that you initally were compaaring
            
            if nums[l] <= nums[mid]:
                if target > nums[mid] or target < nums[l]:
                    l = mid + 1
                else:
                    r = mid - 1
            else:
                if target < nums[mid] or target > nums[r]:
                    r = mid - 1
                else:
                    l = mid + 1


        return l if nums[l] == target else -1