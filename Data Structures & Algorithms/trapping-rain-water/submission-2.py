class Solution:
    def trap(self, height: List[int]) -> int:
        area=0
        L=0
        R=len(height) -1
        lmax=0
        rmax=0
        while(L<R):
            lmax=max(lmax,height[L])
            rmax=max(rmax,height[R])
            if lmax<=rmax:
                area+=(lmax-height[L])
                L+=1
            else:
                area+=(rmax-height[R])
                R-=1
        return area

            

        