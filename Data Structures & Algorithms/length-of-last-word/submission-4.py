class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        if len(s) == 1:
            return 1
        for i in range(len(s) - 1, -1, -1):
            if s[i].isalnum():
                end = i
                for j in range(i, -1, -1):
                    if not s[j].isalnum():
                        start = j + 1
                        return len(s[start: end + 1])
        return 2