class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        window=set()
        for x in nums:
            if x in window:
                return True
            else:
                window.add(x)
        return False