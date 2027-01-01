class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        L=0
        cols=len(matrix[0])
        rows=len(matrix)
        R=cols*rows - 1

        while(L<=R):
            mid=(L+R)//2
            r=mid//cols
            c=mid-r*cols
            if matrix[r][c]<target:
                L=mid+1
            elif matrix[r][c]>target:
                R=mid-1
            else:
                return True
        return False


        