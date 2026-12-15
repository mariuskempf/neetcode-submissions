class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        max_len = 0

        # set to check uniqueness
        hashset = set()

        # Pointers (using index)
        left = right = 0

        while right < len(s):

            while s[right] in hashset:
                hashset.remove(s[left])
                left +=1 # shrink window
            
            max_len = max(max_len, right - left + 1)
            hashset.add(s[right])
            right += 1

        return max_len

