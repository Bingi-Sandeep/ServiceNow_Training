#121. Best Time to Buy and Sell Stock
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