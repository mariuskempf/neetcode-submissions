class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # ...
        # every in put exactly one match

        # x + y = target
        # target - x = y

        seen = {}
        # { "number": "index", ...}

        for idx, num in enumerate(nums):

            complement = target - num
            
            if complement in seen:
                return [seen[complement], idx]
            
            else:
                seen[num] = idx
        
        return []

            

