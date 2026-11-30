class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        

        currMax = nums[0]
        currMin = nums[0]
        res = nums[0] 

        for num in nums[1:]:

            temp = num*currMax

            currMax = max(num, temp, currMin*num)
            currMin= min(num, temp, currMin*num)

            res = max(currMax, res)
        
        return res


