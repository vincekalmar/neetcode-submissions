class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

       
        one = zero = 0

        for two, num in enumerate(nums):
            nums[two] = 2
            
            if num < 2:
                nums[one] = 1
                one += 1
            if num < 1:
                nums[zero] = 0
                zero += 1
        
        
            