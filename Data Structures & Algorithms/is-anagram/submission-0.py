class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # create a hashmap for each
        # character as key and value(frequency of character)
        # compare them - oder doesn't matter

        # early exit:
        if len(s) != len(t):
            return False
        
        # First we fill our hashmap, then we empty it with the second string
        # should be empty at the end, otherwise it's not an Anagram
        
        count = {}

        # Fill the HashMap
        for c in s:
            # default to zero (+1) if not yet in the hashmap
            count[c] = count.get(c, 0) + 1

        # Now empty the HashMap
        for c in t:
            # check if value exists
            if count.get(c, 0) == 0:
                return False
            
            # Reduce it's value by one
            count[c] = count[c] - 1
        
        return True


