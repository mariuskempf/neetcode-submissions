class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        max_water = 0
        left = 0
        right = len(heights) - 1

        # traverse inwards
        while left < right:
            water_new = (right - left) * min(heights[right], heights[left])
            max_water = max(max_water, water_new)

            if heights[left] > heights[right]:
                # move right pointer inwards
                right = right - 1
            else:
                left = left + 1
        
        return max_water
