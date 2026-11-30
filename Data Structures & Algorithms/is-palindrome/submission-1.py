class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        # ignore non-alphanumeric values - isalnum()
        # make everything lowercase

        # Edge cases & pitfalls
        # empty string      --> not possible
        # one char only     --> 

        # non-alphanumeric-values
        # ignore them!
        # move ahead with pointer!

        # two cases at the end
        # odd lenght: point to the same
        # even lenght: take over (right/left)

        # index pointer:
        left, right = 0, len(s) - 1

        # make sure all is lowercase
        s = s.lower()

        while left < right:

            # ignore alphanumeric-values first
            while left < right and not s[left].isalnum():
                left += 1 # move pointer inwards
            while left < right and not s[right].isalnum():
                right -= 1 # move pointer inwards
            
            if s[left] != s[right]:
                return False # Palindrom validation found!
            
            left += 1
            right -= 1
        
        # covers even and odd lenght case
        return True

        # Time: O(n)
        # Space: O(1) --> pointers which do not grow
        # n 
            




