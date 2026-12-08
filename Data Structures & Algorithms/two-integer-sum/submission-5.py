class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # you could sort the array (likely in O(n log n))
        # and then use two pointer whihc would be O(n)
        # that would ve in O(1) as sorting happens in-place

        # Let's use hashing
        # it should be in O(n) time and O(n) Space

        hashmap = {}

        for idx, value in enumerate(nums):
            if target - value in hashmap:
                # found
                return [hashmap[target-value], idx]
            
            else:
                hashmap[value] = idx
        
        return []

        # Target 7
        # 3 --> check Hashmap for 4 (not there)
        # add 3 to the HashMap
        # 4 --> check HashMap for 3 (is there)
        # We found a pair that sums up to the target 7