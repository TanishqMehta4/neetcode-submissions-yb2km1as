class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        orderdict = {char:i for i,char in enumerate(order)}
        # {h:0,l:1...}
        for i in range(1,len(words)):
            for j in range(len(words[i-1])):
                if j >= len(words[i]):
                    return False
                if orderdict[words[i-1][j]] > orderdict[words[i][j]]:
                    return False
                if orderdict[words[i-1][j]] < orderdict[words[i][j]]:
                    break
        return True