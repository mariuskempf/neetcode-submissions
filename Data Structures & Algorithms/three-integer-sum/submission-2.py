class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Sort numbers, fix one pointer, apply pair-sum and compare
        # with the fix value - if zero, a triples was found!

        triplets = []
        nums.sort()

        for idx, x in enumerate(nums):
            # you can only reach 0 if not everything is positive!
            if x > 0:
                break

            if idx > 0 and nums[idx] == nums[idx-1]:
                # skip was we have same values here
                continue

            two_sum_pairs = self.two_pair_sorted(
                nums= nums,
                start = idx+1,  # do not start on same index
                target = -x,    # target must be negative
            )
            for pair in two_sum_pairs:
                triplets.append([x] + pair)

        return triplets


    def two_pair_sorted(self, nums: List[int], start: int, target: int) -> List[int]:
        
        pairs_found = []

        # Start is the index from which we start
        left = start
        right = len(nums) - 1

        while left < right:
            two_sum = nums[left] + nums[right]
            
            # If found, add values to results list
            if two_sum == target:
                pairs_found.append([nums[left], nums[right]])
                
                left = left +1
                # now we have to avoid adding duplicates by moving further
                while left < right and nums[left] == nums[left - 1]:
                    left = left + 1
            
            elif two_sum < target:
                left = left + 1 # move pointer to right

            elif two_sum > target:
                right = right - 1 # move pointer to left

        return pairs_found


            


        