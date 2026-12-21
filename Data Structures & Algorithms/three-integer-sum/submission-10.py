class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        three_sums = []

        nums.sort() # O(n log(n))

        # for example:
        # [-4,-1,-1,0,1,2]

        # go through all elements
        for i in range(len(nums)):

            if nums[i] > 0:
                break

            # skip duplicates on first index
            if i > 0 and nums[i] == nums[i-1]:
                continue
            
            # Now TwoSum over reminder of array
            left = i + 1
            right = len(nums) - 1
            target = -nums[i]

            while left < right:
                if nums[left] + nums[right] > target:
                    right -= 1
                elif nums[left] + nums[right] < target:
                    left += 1
                else:
                    three_sums.append([nums[i], nums[left], nums[right]])

                    left += 1
                    right -= 1
                    
                    # continue moving in in case of duplicates
                    while nums[left] == nums[left -1] and left < right:
                        left += 1

        return three_sums
