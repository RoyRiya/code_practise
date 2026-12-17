class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a=set()
        for b in nums:
            if b in a:
                return True
            else:
                a.add(b)
        return False