class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        freq = 0
        count = defaultdict(int)
        l = 0
        res = 0
        for r, char in enumerate(s):
            count[char] += 1
            freq = max(freq, count[char])

            if (r - l + 1) - freq <= k:
                res = max(res, (r-l+1))
            else:
                if count[char] == freq: freq -= 1
                count[s[l]] -= 1
                l+= 1

        return res
                
            
            
