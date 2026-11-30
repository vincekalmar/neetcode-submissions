class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def robHelper(nums):
            dp = [0] * (len(nums) + 2)

            for i in range(len(nums)):
                dp[i+2] = max(nums[i] + dp[i], dp[i+1])
            
            return dp[-1]
        
        return max(robHelper(nums[1:]), robHelper(nums[:-1]))


