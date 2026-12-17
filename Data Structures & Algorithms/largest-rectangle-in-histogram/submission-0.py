class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack=[]
        max_area=0
        n=len(heights)
        for index,height in enumerate(heights):

            while(len(stack)>0 and heights[stack[-1]]> heights[index]):  
                top=stack.pop()
                if len(stack)>0:
                    width=index-stack[-1]-1
                else:
                    width=index

                max_area=max(max_area,width*heights[top])
            stack.append(index)

        while(len(stack)>0):  
            top=stack.pop()
            if len(stack) > 0:
                width=n-stack[-1]-1
            else:
                width=n
            max_area=max(max_area,width*heights[top])

        return max_area

        

