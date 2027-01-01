class Solution:
    def get_hours(self,rate,piles):
        count_hr=0
        for i in piles:
            count_hr+=i//rate
            if i%rate!=0:
                count_hr+=1
        return count_hr


    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        L=1
        R=max(piles)
        min_k=0
        while(L<=R):
            mid=(L+R)//2
            if self.get_hours(mid,piles)>h:
                L=mid+1
            elif self.get_hours(mid,piles)<=h:
                min_k=mid
                R=mid-1
        return min_k
            



        