class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums=sorted(nums)
        result=[]
        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            if nums[i]>0: ## because all the other values will be greater than zero the kth and jth.
                break
            L=i+1
            R=len(nums)-1
            while(L<R):
                if (nums[i]+nums[L]+nums[R])>0:
                    R=R-1
                elif (nums[i]+nums[L]+nums[R])<0:
                    L=L+1
                else:
                    result.append([nums[L],nums[R],nums[i]])
                    L=L+1
                    R=R-1
                    while(L<R and nums[L]==nums[L-1]):
                        L+=1
                    while(L<R and nums[R]==nums[R+1]):
                        R=R-1

        return result








        