class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        j=set(nums)
        print(j)
        if len(j)==len(nums):
            return False
        return True
        