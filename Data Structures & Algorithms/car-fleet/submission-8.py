class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_pairs = sorted(zip(position, speed), key=lambda pair: pair[0],reverse=True)
        stack=[]
        for p,s in sorted_pairs:
            t=(target-p)/s
            if len(stack)>0 and t<=stack[-1]:
                continue
            else:
                stack.append(t)

        return len(stack)

        