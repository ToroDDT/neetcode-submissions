class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        wordOne = "".join(sorted(s))
        wordTwo= "".join(sorted(t))
        return wordOne == wordTwo
            