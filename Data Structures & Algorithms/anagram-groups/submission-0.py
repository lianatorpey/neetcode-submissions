from collections import defaultdict
from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        
        for word in strs:
            # Convert sorted list to a tuple so it is hashable
            key = tuple(sorted(word))
            # Append directly to the list stored at groups[key]
            groups[key].append(word)
            
        # Cast dict_values to a standard list
        return list(groups.values())
