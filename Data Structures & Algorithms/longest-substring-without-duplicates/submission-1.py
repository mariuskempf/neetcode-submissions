class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # max_len = 0

        # # set to check uniqueness
        # hashset = set()
        # prev_index

        # # Pointers (using index)
        # left = right = 0

        # while right < len(s):

        #     while s[right] in hashset:
        #         hashset.remove(s[left])
        #         left +=1 # shrink window
            
        #     max_len = max(max_len, right - left + 1)
        #     hashset.add(s[right])
        #     right += 1

        # return max_len

        # Hasmap to keep track of indxes
        last_seen = {}
        max_len = 0

        left = right = 0

        for right, c in enumerate(s):
            
            if c in last_seen and last_seen[c] >= left:
                # jump forward
                left = last_seen[c] + 1
            
            last_seen[c] = right

            max_len = max(max_len, right - left + 1)

        return max_len
