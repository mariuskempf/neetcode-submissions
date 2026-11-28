# Notes
# 

class Solution:
    # def twoSum(self, nums: List[int], target: int) -> List[int]:
        
    #     for i in range(0, len(nums)):
    #         for j in range(i+1, len(nums)):
    #             two_sum = nums[i] + nums[j]
    #             if two_sum == target:
    #                 return [i, j]
    #     return []

    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # two pointer approach
        seen = {}
        for idx, x in enumerate(nums):
            diff = target - x
            if diff in seen:
                return [seen[diff], idx]
            else:
                # add element to index
                seen[x] = idx
        return []


    