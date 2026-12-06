class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        # let's take everything lowercase
        # ignore non-alphanumeric things - skip them by checkinf ofr isalnum()?
        # move ahead if it's non-alphanumeric
        # Note: we could go through everythign and remove non-alphanumeric, but that
        # would mean we go through it with O(n) time

        # compare left and right element --> must match, if not, then no palindrome
        
        # Odd vs. Even lenght
        # odd - pointer point to the same
        # even - pointer take over

        # make everything lowercase
        word = s.lower()

        left = 0
        right = len(word) - 1

        while left < right:
            # first check for non-alphanumeric
            while left < right and not word[left].isalnum():
                # move left pointer inwards
                left += 1
            while left < right and not word[right].isalnum():
                # move right pointer inwards
                right -= 1

            if word[left] != word[right]:
                return False
            
            # Move pointers inwards to neext pair
            left += 1
            right -= 1

        # No rule violation found
        return True
        