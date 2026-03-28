def maxProfit(prices):
    min_value=prices[0]
    max_profit=0

    for i in range(1,len(prices)):
        profit=prices[i] - min_value
        if (profit>max_profit):
            max_profit=profit
        if (prices[i]<min_value):
            min_value=prices[i]
    
    return max_profit
prices=[7,1,5,3,6,4]
print(maxProfit(prices))