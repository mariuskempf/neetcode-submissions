class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # assumptions:
        # lowercase
        # at least one entry given

        hashmap = {}

        for entry in strs:
            # first sort entry
            # key = "".join(sorted(entry))

            # if not key in hashmap:
            #     hashmap[key] = []

            char_count = tuple(self._character_counter(word=entry))

            if char_count not in hashmap:
                hashmap[char_count] = []
            
            hashmap[char_count].append(entry)
                
        return list(hashmap.values())

    def _character_counter(self, word: str) -> []:
        # create empty list with 26 fields
        counter = [0] * 26
        
        for char in word:
            idx = ord(char) - ord("a")
            counter[idx] += 1
        return counter
