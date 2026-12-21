class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        result = {}
        # { 'acc': ['...', '...',...]}

        for word in strs:
            w_sorted = "".join(sorted(word))

            if w_sorted not in result:
                result[w_sorted] = [word]
            
            else:
                result[w_sorted].append(word)
        
        return list(result.values())