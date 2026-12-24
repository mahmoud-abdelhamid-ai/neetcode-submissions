class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dic={}
        for i in nums:
            dic[i]=0
        for i in nums:
            if dic[i]==1:
                return True
            else:
                dic[i]+=1

        return False 