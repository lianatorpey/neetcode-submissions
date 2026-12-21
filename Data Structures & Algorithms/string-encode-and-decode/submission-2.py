class Solution:
    def encode(self, strs: list[str]) -> str:
        # Build a list first and join once at the end (faster than +=)
        return "".join(f"{len(word)}#{word}" for word in strs)

    def decode(self, s: str) -> list[str]:
        res = []
        i = 0
        
        while i < len(s):
            # Find the index of '#' starting from i (replaces the j loop!)
            hash_idx = s.find("#", i)
            
            # Everything between i and '#' is the number
            length = int(s[i:hash_idx])
            
            # Start right after '#', grab 'length' characters
            start = hash_idx + 1
            res.append(s[start : start + length])
            
            # Jump i straight to the start of the next number
            i = start + length
            
        return res
