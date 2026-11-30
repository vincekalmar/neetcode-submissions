class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        cand1 = cand2 = None
        c1 = c2 = 0

        for num in nums:

            if c1 == 0 or cand1 == num:
                cand1 = num
                c1 += 1
            elif c2 == 0 or cand2 == num:
                cand2 = num
                c2 += 1
            else:
                c1 -= 1
                c2 -= 1
        
        c1 = c2 = 0

        for num in nums:
            if cand1 == num:
                c1 += 1
            elif cand2 == num:
                c2 += 1
        
        if c1 > n // 3 and c2 > n//3:
            return [cand1, cand2]
        elif c1 > n // 3:
            return [cand1]
        elif c2 > n // 3: 
            return [cand2]
        else:
            return[]
                

            
