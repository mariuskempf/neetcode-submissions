class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        # ...

        nums.sort()

        triplets = []
        
        # e.g.
        # [-4,-1,-1,0,1,2]

        for idx, value in enumerate(nums):

            if value > 0:
                break # sum of zero not reachable
            if value == nums[idx-1] and idx > 0:
                continue # skip duplicates

            left, right = idx + 1, len(nums) - 1

            while left < right:
                
                if value + nums[left] + nums[right] < 0:
                    left += 1
                elif value + nums[left] + nums[right] > 0:
                    right -= 1
                else:
                    # triplet found
                    triplets.append([value, nums[left], nums[right]])
                    left += 1
                    
                    # Skip duplicates before we continue
                    while left < right and nums[left] == nums[left-1]:
                        left += 1

        return triplets
                    



        