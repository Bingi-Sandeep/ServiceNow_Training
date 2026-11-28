#121. Best Time to Buy and Sell Stock
#Brute force
def maxProfit(prices):
        max_profit = 0
        for i in range(len(prices) - 1):
            for j in range(i, len(prices)):
                day_profit = prices[j] - prices[i]
                max_profit = max(max_profit, day_profit)
        return max_profit
print(maxProfit([7,1,5,3,6,4]))

#Diff Method
def maxProfit(prices):
        ans = 0
        buy = prices[0]
        for i in range(1, len(prices)):
            if buy > prices[i]:
                buy = prices[i]
            else:
                ans = max(ans, prices[i] - buy)
        return ans
print(maxProfit([7,1,5,3,6,4]))