class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # target = x + y

        # Naive | brute-force:
        # nested loop, comparing all possibilities
        # Time O(n2) - because it's going through n elements twice
        # Space O(1) as we only save the matching index pair once

        # Inward traversal with two pointers (left, right)
        # Sum to big, lower (move right pointer inwards)
        # sum to smal increase (move left pointer inwards)

        # ! 1-indexed - means we start with 1 as first index!

        # Potential edge cases:
        # empty list    --> but it's min 2
        # even/odd      --> irrelevant here, 

        # index pointers
        left, right = 0, len(numbers) - 1

        while left < right:
            two_sum = numbers[left] + numbers[right]

            if two_sum == target:
                # done!
                return [left + 1 , right + 1]
            
            elif two_sum < target:
                # to small - increase some by moving left pointer inwards
                left += 1
            else:
                # to large - decrease some by moving right pointer inwards
                right -= 1
        
        # non found, return empty List
        return []

 

