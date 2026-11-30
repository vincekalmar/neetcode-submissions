class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        def expand(i, j):
            l, r = i, j

            while l >= 0 and r < len(s) and s[l] == s[r]:
                l-=1
                r+=1
            
            return s[l+1:r]


        maxLen = 0
        res = ""
        for i, char in enumerate(s):

            sub1 = expand(i, i)

            sub2 = expand(i, i+1)
            
            if len(sub1) >= maxLen or len(sub2) >= maxLen:
                if len(sub1) > len(sub2):
                    maxLen = len(sub1)
                    res = sub1
                else:
                    maxLen = len(sub2)
                    res = sub2
        return res

        

        


