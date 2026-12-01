class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # Naive:
        # two loops. First one goes over first element. Second one
        # over second tring, searches for match and removes it from there
        # t should be empty at the end
        # O(n2) time complexity
        # O(1) space complexity (?)

        # first check equal lenght
        if len(s) != len(t):
            return False

        counter = {} # {character: count}

        # Fill Counter (start with one if value not yet in there)
        for c in s:
            counter[c] = counter.get(c, 0) + 1

        # Empty Counter
        for c in t:
            if counter.get(c, 0) == 0:
                # c not found in counter
                return False
            counter[c] -= 1
        
        return True
        