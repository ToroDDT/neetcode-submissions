class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        res = []
        for s in strs:
            anagram = "".join(sorted(s))
            if anagram not in anagrams:
                anagrams[anagram] = [s]
            else:
                anagrams[anagram].append(s)
        for values in anagrams.values():
            res.append(values)
        return res