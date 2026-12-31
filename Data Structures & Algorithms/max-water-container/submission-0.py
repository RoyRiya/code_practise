class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area=0
        L=0
        R=len(heights)-1

        while(L<R):
            area=(R-L)*min(heights[L],heights[R])
            max_area=max(max_area,area)
            if heights[L]<=heights[R]:
                L=L+1
            else:
                R=R-1

        return max_area
        