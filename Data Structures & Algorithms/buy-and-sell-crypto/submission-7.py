class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 0
        sell = 1
        profit = 0

        while buy < sell and sell < len(prices):
            if prices[buy] >= prices[sell]:
                buy = sell
                sell += 1

            else:
                profit = max(profit, (prices[sell]-prices[buy]))
                sell+=1
        return profit