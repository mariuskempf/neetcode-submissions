class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # Return the lenght of the longest uniform substring
        #
        # k is the amount of character that may be exchanged

        frequencies = {}    # character -> frequency
        highest_freq = 0
        max_len = 0

        left = right = 0

        while right < len(s):

            frequencies[s[right]] = frequencies.get(s[right], 0) + 1
            highest_freq = max(highest_freq, frequencies[s[right]]) # check if last updated is new max

            # window-length - numberofmostcommoncharacter 
            chars_to_replace = (right - left + 1) - highest_freq

            if chars_to_replace > k:
                # not uniform
                frequencies[s[left]] -= 1 # lower count for character
                # --> slide
                left += 1

            max_len = max(max_len, right - left + 1)
            right += 1
        
        return max_len
                
