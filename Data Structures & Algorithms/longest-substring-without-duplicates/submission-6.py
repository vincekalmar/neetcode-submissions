class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
       

        l = 0
        seenAt = {}
        res = 0
        for r, char in enumerate(s):
            if char in seenAt:
                l = max(l, seenAt[char] + 1)

            seenAt[char] = r
            res = max(r-l+1, res)
        return res
            