class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        i = 0
        arr = []
        while i < len(s):
            idx = s.index("#", i)
            length = int(s[i:idx])
            word = s[idx + 1 : idx + 1 + length]
            i = idx + 1 + length
            arr.append(word)
        
        return arr

