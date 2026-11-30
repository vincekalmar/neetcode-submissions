class Solution:
    def countSubstrings(self, s: str) -> int:
        
        def expand(i,j):
            l, r = i, j
            c = 0
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l-=1
                r+=1
                c += 1
            return c
        
        count = 0
        for i in range(len(s)):

            count += expand(i,i)
            count += expand(i,i+1)

        return count
            
