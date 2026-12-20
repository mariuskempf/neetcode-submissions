class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        longest = 0

        window_chars = set()

        left = 0

        for right in range(len(s)):

            while s[right] in window_chars:
                window_chars.remove(s[left])
                left += 1
            
            window_chars.add(s[right])
            
            size = right - left + 1
            longest = max(longest, size)
        


        return longest
        