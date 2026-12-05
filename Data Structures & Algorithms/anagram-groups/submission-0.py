class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # asume all lowercase
        
        groups = {}

        for string in strs:
            key = "".join(sorted(string))

            if key not in groups:
                # add group
                groups[key] = []
            
            groups[key].append(string)

        return list(groups.values())