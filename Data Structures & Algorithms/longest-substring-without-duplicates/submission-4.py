class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        longest = 0

        # window_chars = set()
        window_chars = {}

        left = 0

        for right in range(len(s)):

            # We never remove a character entry
            # we only updadtes the index when it last appeared!
            # that's why we need to ensure , the left pointer never is being
            # update to point to a previous one
            if s[right] in window_chars:
                left = max(window_chars[s[right]] + 1, left)
            
            # window_chars.add(s[right])
            window_chars[s[right]] = right
            
            size = right - left + 1
            longest = max(longest, size)
        
        return longest
        