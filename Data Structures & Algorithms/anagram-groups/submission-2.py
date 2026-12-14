class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # assumptions:
        # lowercase
        # at least one entry given

        hashmap = {}

        for entry in strs:
            # first sort entry
            key = "".join(sorted(entry))

            if not key in hashmap:
                hashmap[key] = []

            hashmap[key].append(entry)
                
        return list(hashmap.values())