class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        p1 = 0
        p2 = 0
        res = []
        for i in range(max(len(word1), len(word2))):
            if p1 < len(word1):
                res.append(word1[p1])
                p1 += 1
            if p2 < len(word2):
                res.append(word2[p2])
                p2 += 1
        return "".join(res)
