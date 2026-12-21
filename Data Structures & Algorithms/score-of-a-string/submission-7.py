class Solution:
    def scoreOfString(self, s: str) -> int:
        res = 0
        for i in range(len(s) - 1):
            for j in range(i + 1, i + 2):
                res += abs(ord(s[i]) - ord(s[j]))
        return res