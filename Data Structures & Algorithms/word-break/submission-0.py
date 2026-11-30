class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        

        dp = [False] * (len(s) + 1)
        dp[0] = True

        wordDict = set(wordDict)

        for i, c in enumerate(s):
            
            for j in range(i, len(s)):
                temp = s[i:j+1]
                if temp in wordDict and dp[i]:
                    dp[j+1] = True
        
        return dp[-1]


