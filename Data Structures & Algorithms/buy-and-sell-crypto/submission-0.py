class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        mostProfit = 0
        lowestPrice = prices[0]

        for price in prices:
            if price > lowestPrice:
                curProfit = price - lowestPrice
                mostProfit = max(mostProfit, curProfit)

            lowestPrice = min(lowestPrice, price)

        return mostProfit