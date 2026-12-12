class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        count = {}
        
        for c in words[0]:
                count[c] = 1 + count.get(c, 0)
        for w in words:
            count2 = {}
            for c in w:
                count2[c] = 1 + count2.get(c, 0)
            for c in count:
                count[c] = min(count[c], count2.get(c, 0))
        print(count2)

        res = []
        for c in count:
            for i in range(count[c]):
                res.append(c)
        return res

            