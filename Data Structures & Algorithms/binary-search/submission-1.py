class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        left = 0
        right = len(nums)

        while left < right:
            mid = (right + left) // 2

            if nums[mid] >= target:
                right = mid # inclusive
            else: # mid < target
                left = mid + 1 # exlcusive 
        
        if left < len(nums) and nums[left] == target:
            return left
        else:
            return -1
        