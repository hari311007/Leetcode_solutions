class Solution(object):
    def maxProfit(self, prices):
        min_val=float('inf')
        profit=0
        for i in prices:
            if i<min_val:
                min_val=i
            elif (i-min_val)>profit:
                profit=i-min_val
        return profit if (profit>0) else 0
        