
def maxSubArray(nums):
        maxSoFar = nums[0]
        currentSum = nums[0]
        
        for i in range(1, len(nums)):
            if (currentSum < 0):
                currentSum = 0
            currentSum += nums[i]
            if (currentSum > maxSoFar):
                maxSoFar = currentSum
                
        return maxSoFar
nums=[1,2,3,45,]
print(maxSubArray(nums))