class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        triplets = []

        nums.sort() # O(n log n)

        for idx, value in enumerate(nums):
            if value > 0:
                # we can't reacht the target of zero without negative values
                break
            
            if value == nums[idx -1] and idx > 0:
                # skip duplicates 
                continue

            # Two Pointer through sub-array
            left, right = idx + 1, len(nums) - 1

            while left < right:
                three_sum = value + nums[left] + nums[right]

                if three_sum < 0:
                    # move left pointer inwards
                    left += 1
                elif three_sum > 0:
                    # move right pointer inwards
                    right -= 1
                else:
                    # triplet match
                    triplets.append([value, nums[left], nums[right]])

                    # move pointers
                    left += 1
                    right -= 1

                    # handle duplicates
                    # duplicate is if value2 and value3 combination appear twice in this inner loop
                    # so it's enough if we alter value2 guranteed
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
        
        return triplets
            