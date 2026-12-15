class Solution:
    def isHappy(self, n: int) -> bool:
        
        # Happy Number
        # e.g. n=23
        # 2**2 + 3**2 = 4 + 9 = 13
        # 13
        # 1**2 + 3**2 = 1 + 9 = 10
        # 10
        # 1**2 + 0**2 = 1
        # Happy Number!

        # fast * slow pointer
        # if they meet, we have a circle
        # it fast ends up on 1, we have a happy number

        fast = slow = n

        while True:
            # Move pointer ahead
            slow = self._get_next_number(slow)
            fast = self._get_next_number(self._get_next_number(fast))

            if fast == 1:
                return True # Happy!
            if fast == slow:
                return False # Circle!


    def _get_next_number(self, x: int) -> int:
        new_number = 0
        
        while x > 0:
            digit = x % 10          # e.g. 13 % 10 = 3
            new_number += digit**2 
            x = x // 10             # e.g. 13 // 10 = 1

            # 8 // 10 = 0 --> done!
        
        return new_number