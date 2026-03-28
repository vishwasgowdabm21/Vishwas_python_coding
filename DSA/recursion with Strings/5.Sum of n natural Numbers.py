import sys
sys.setrecursionlimit(5001)
def sumofNaturalNumbers(n):
    if (n==1):
        return 1
    smallans=sumofNaturalNumbers(n-1)
    ans=n+smallans
    return ans
print(sumofNaturalNumbers(5))
def sumofNaturalNumbers(n):
    if (n==1):
        return 1
    return n+sumofNaturalNumbers(n-1)
print(sumofNaturalNumbers(5000))
