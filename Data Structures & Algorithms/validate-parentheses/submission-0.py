class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for bracket in s:
            if bracket=='{' or bracket=='[' or bracket=='(':
                stack.append(bracket)
            else:
                if bracket=='}' and len(stack)>0 and stack[-1]=='{':
                    stack.pop(-1)
                elif bracket==']' and len(stack)>0 and stack[-1]=='[':
                    stack.pop(-1)
                elif bracket==')' and len(stack)>0 and stack[-1]=='(':
                    stack.pop(-1)
                else:
                    return False
        if len(stack)==0:
            return True
        else:
            return False
        