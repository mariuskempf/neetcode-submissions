class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Don't forget to normalize by using lowercase when comparing
        
        left, right = 0, len(s) - 1

        while left < right:

            # move right while not alphanumeric
            while left < right and not s[left].isalnum():
                left = left + 1

            # move left while not alphanumeric
            while left < right and not s[right].isalnum():
                right = right - 1
            
            # check if palindrome fails
            if s[left].lower() != s[right].lower():
                return False

            left = left + 1
            right = right - 1
        
        return True
            