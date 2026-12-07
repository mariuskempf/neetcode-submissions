class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        # ...
        # right - left --> width
        # height
        # height * width = volume of water --> that we need to maximize

        # Given two bars, the smaller one is the limiting one for max_vol
        # So in order to potentially in crease teh volume, we need to exchange
        # the smaller one.
        # Exchaning the bigger one, can't increase the volume

        # Edge Case:
        # Both bars same height - what now? Two possibilites
        # - move both
        # - move just one (which one shouldn't matter)
        # Not sure - but same bet is to just move one

        
        # Naive: go through all combinations
        # nested loop - therefore O(n2) with O(1)
        
        # Two pointer approach

        left = 0
        right = len(heights) - 1

        max_volume = 0

        while left < right:
            lenght = right - left
            width = min(heights[left], heights[right])

            max_volume = max(max_volume, lenght*width)

            # move pointer
            if heights[left] < heights[right]:
                left += 1
            elif heights[left] > heights[right]:
                right -= 1
            else:       # same height
                left += 1
        
        return max_volume
