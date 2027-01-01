class Solution:
    def findMin(self, nums: List[int]) -> int:
        L=0
        R=len(nums)-1
        n=len(nums)

        if n>=3:
            while(L<=R):
                mid=(L+R)//2
                if mid+1<n and nums[mid+1]<nums[mid] and mid-1>=0 and nums[mid-1]<nums[mid]:
                    return nums[mid+1]
                elif mid-1>=0 and nums[mid-1]>nums[mid] and mid+1<n and nums[mid+1]>nums[mid]:
                    return nums[mid]
                elif mid-1>=0 and nums[mid-1]<nums[mid] and nums[mid]<nums[R]:
                    R=mid-1
            #elif mid-1>=0 and nums[mid-1]<nums[mid] and nums[L]>nums[R]:
                else:
                    L=mid+1
        else:
            if n==1:
                return nums[0]
            else:
                return min(nums[0],nums[1])

        return nums[0]

        