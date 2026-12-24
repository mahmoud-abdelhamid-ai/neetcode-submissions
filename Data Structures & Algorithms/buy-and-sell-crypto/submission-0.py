class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l=0
        r=1
        mx=0
        for i in range(len(prices)-1):
            if (prices[r] > prices[l]) :
                mx=max(prices[r]-prices[l],mx)
                r+=1
            else:
                l=r
                r=r+1

        return mx