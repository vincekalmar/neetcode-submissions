class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s1) > len(s2): return False



        count1 = Counter(s1)
        count2 = defaultdict(int)

        l = 0

        for r, char in enumerate(s2):
            if r-l+1 > len(s1):
                count2[s2[l]] -= 1
                if count2[s2[l]] <= 0:
                    del count2[s2[l]]
                l+=1
            count2[char] += 1
            if count1 == count2: 
                return True
        
        return False
            
            
                
