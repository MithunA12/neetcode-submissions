from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = defaultdict(int)

        for str in strs:
            val = "".join(sorted(str))
            if val in map:
                map[val].append(str)
            else:
                map[val] = [str]
        
        return list(map.values())
        
        