class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        result=[0]*len(temperatures)
        for index,value in enumerate(temperatures):
            if len(stack)>0:
                while(len(stack)>0 and value>stack[-1][1]):
                    result[stack[-1][0]]=index-stack[-1][0]
                    stack.pop()
                stack.append((index,value))
            else:
                stack.append((index,value))
        return result





        