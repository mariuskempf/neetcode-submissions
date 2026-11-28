class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # initialize pointers
        left = 0
        right = len(numbers) - 1

        # now inverse traverse
        while left < right:
            # do someting
            two_sum = numbers[left] + numbers[right]
            
            if two_sum == target:
                return [left +1, right +1]
            
            if two_sum < target:
                # sum too small: move pointer right to increase sum
                left = left + 1

            if two_sum > target:
                # sum too big: move pointer left to decrease sum
                right = right - 1
        
        return []
        