class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
       

        people.sort()

        l = 0
        r = len(people) - 1
        count = 0
        boat = 0
        cap = 2

        while l <= r:
            
            while l<=r and boat + people[r] <= limit and cap > 0:
                boat += people[r]
                r -= 1
                cap -= 1

            while l <= r and boat + people[l] <= limit and cap > 0:
                boat += people[l]
                l+=1
                cap -=1
            
            count += 1
            boat = 0
            cap = 2
        
        return count



        