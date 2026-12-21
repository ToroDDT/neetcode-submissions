class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        l = 0
        r  = 0
        while l < len(s) and r < len(t):
            if s[l] == t[r]:
                l += 1
                r += 1
            elif s[l] != t[r]:
                while l < len(s) and s[l] != t[r]:
                    l += 1
                continue
        return len(t[r:])
            