class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums) 

        dp = [0] * (n+2)

        for i in range(0,n):
            dp[i+2] = max(nums[i] + dp[i], dp[i+1])
        
        return dp[-1]


     