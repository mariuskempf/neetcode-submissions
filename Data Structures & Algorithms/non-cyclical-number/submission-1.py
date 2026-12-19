class Solution:
    def isHappy(self, n: int) -> bool:
        
        seen = set()

        number = n

        while number not in seen:
            seen.add(number)
            number = self.get_next(number)
            
            # check if happy
            if number == 1:
                return True
        
        return False

    
    def get_next(self, x: int) -> int:
        result = 0
    
        while x > 0:
            digit = x % 10
            result += digit * digit
            x = x // 10 # rest

        return result


        