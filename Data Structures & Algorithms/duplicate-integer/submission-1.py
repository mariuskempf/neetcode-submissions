class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashset = set()

        for value in nums:
            if value in hashset:
                return True
            else:
                hashset.add(value)
        
        return False