class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        delta={}
        for i,j in enumerate(nums):
            delta[j]=i
        l=len(nums)
        for i in range(l):
            diff=target-nums[i]
            if diff in delta:
                if i!=delta[diff]:
                    if i< delta[diff]:
                        return [i,delta[diff]]
                    else:
                        return [delta[diff],i]
                else:
                    continue
            else:
                continue
    