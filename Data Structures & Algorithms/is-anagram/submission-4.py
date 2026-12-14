class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        countS, countT = {}, {}

        # check for same lengths which is a must
        if len(s) != len(t):
            return False

        # for character in s:
        #     if character in countS:
        #         countS[character] += 1
        #     else:
        #         countS[character] = 1
        
        # for character in t:
        #     if character in countT:
        #         countT[character] += 1
        #     else:
        #         countT[character] = 1

        for character in s:
            countS[character] = countS.get(character, 0) + 1
        for character in t:
            countT[character] = countT.get(character, 0) + 1

        # Check if same, return result
        return countT == countS


        