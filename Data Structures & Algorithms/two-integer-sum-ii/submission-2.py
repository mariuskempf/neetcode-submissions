class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # sorted in ascending order
        # 1-indexed
        # exactly one solution
        # S O(1) expected --> no HashMap/HashSet as it's O(n)

        # as there will alsywas exactly one solution, we don't need to worry about duplicates


        # Two-Pointer approach
        left = 0
        right = len(numbers) - 1

        while left < right:
            two_sum = numbers[left] + numbers[right]

            if two_sum == target:
                return [left + 1, right + 1] # 1-indexed!
            elif two_sum < target:
                left += 1 # move left pointer inwards
            else:
                right -= 1 # move right pointer inwards
        
        return []
        