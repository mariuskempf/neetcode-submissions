class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        result = []
        nums.sort() # O(n log n)

        for idx, value in enumerate(nums):
            # Check if all are positive (zero as sum not possible)
            if value > 0:
                break
            # Skip duplicates
            if idx > 0 and nums[idx] == nums[idx-1]:
                continue
            
            # Pointers for two-sum
            left, right = idx + 1, len(nums) -1

            while left < right:
                three_sum = nums[left] + nums[right] + value

                if three_sum < 0:
                    # move left pointer inwards
                    left += 1
                elif three_sum > 0:
                    # move right pointer inwards
                    right -= 1
                else:
                    result.append([nums[left], nums[right], value])
                    left += 1
                    right -= 1
                    # skip duplicates if any
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

        return result