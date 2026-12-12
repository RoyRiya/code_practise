class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        preprod=[]
        postprod=[]
        output=[]
        l=len(nums)
        p=1
        for i in nums:
            p=p*i
            preprod.append(p)
        p=1
        for i in range(l-1,-1,-1):
            p=p*nums[i]
            postprod.append(p)
        postprod=postprod[::-1]
        for i in range(l):
            prod=1
            if i-1>=0:
                prod=prod*preprod[i-1]
            if i+1<l:
                prod=prod*postprod[i+1]
            output.append(prod)

        return output


        

        