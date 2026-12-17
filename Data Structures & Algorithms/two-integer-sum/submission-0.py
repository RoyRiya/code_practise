class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        delta=dict()
        for i,j in enumerate(nums):
            delta[j]=i

        length=len(nums)  
        for i in range(length):
            diff=target-nums[i]
            if diff in delta:
                if delta[diff]!=i:
                    if i<delta[diff]:
                        return [i,delta[diff]]
                    else:
                        return [delta[diff],i]
                