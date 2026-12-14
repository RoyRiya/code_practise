class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        a=set(nums)
        longest_streak=0

        for i in a:
            if i-1 not in a:
                current_seq=i
                current_streak=1
                while(current_seq+1 in a):
                    current_seq+=1
                    current_streak+=1
                longest_streak=max(current_streak,longest_streak)

        return longest_streak


        
