class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        result = {}
        # { 'acc': ['...', '...',...]}

        # for word in strs:
        #     w_sorted = "".join(sorted(word))

        #     if w_sorted not in result:
        #         result[w_sorted] = [word]
            
        #     else:
        #         result[w_sorted].append(word)
        
        # return list(result.values())

        for word in strs:
            count = self.count_characters(word)
            
            if count not in result:
                result[count] = [word]
            else:
                result[count].append(word)
        
        return list(result.values())


    def count_characters(self, word: str) -> tuple:
        counter = [0] * 26
        for c in word:
            c_id = ord(c) - ord("a")
            counter[c_id] += 1
        return tuple(counter)