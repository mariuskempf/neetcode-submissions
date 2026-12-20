class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        
        # lower bound search
        lower = self._lower_bound_search(nums, target)
        # upper bound search
        upper = self._upper_bound_search(nums, target)

        # return the two indices
        return [lower, upper]
    
    def _lower_bound_search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid
            
        # if nums[left] == target and left < len(nums):
        if nums and nums[left] == target:
            return left
        else:
            return -1
    
    def _upper_bound_search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (right + left) // 2 + 1

            if nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                left = mid
        
        if nums and nums[right] == target:
            return right
        else:
            return -1
