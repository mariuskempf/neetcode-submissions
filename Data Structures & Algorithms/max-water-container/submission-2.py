class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        # ...
        # track the max_volumne
        # container height is detemrined by lower height of the two
        
        # inward traversal with two pointers

        # How to increase current volume? Move the lower one inside
        # What if same height?
        # move both, as it doesn't matter

        left, right = 0, len(heights) - 1

        max_volume = 0

        while left < right:
            width = right - left
            height = min(heights[left], heights[right])
            volume = width * height
            
            # set new max, if given
            if volume > max_volume:
                max_volume = volume

            # move pointer
            if heights[left] < heights[right]:
                left += 1
            elif heights[left] > heights[right]:
                right -= 1
            else:
                # move both inwards
                left += 1
                right -= 1
        
        return max_volume
