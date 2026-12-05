class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # not sorted!
        # eaxctly one solution (pair) that matches the target

        # x + y = target
        # target - x = y
        # use complement!

        hashmap = {} # value: idx

        for idx, value in enumerate(nums):
            complement = target - value

            if complement in hashmap:
                return [hashmap[complement], idx]
            
            hashmap[value] = idx
    
        return []




        