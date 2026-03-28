import sys
sys.setrecursionlimit(100000000)
def sumArray(l1):
    if len(l1)==0:
        return 0
    sumofleftoverarray=sumArray(l1[1:])
    ans=l1[0]+sumofleftoverarray
    return ans
l1=[1,2,3,4,5]
print(sumArray(l1))
def sumArray(l2):
    if len(l2)==0:
        return 0
    ans=l2[0]+sumArray(l2[1:])
    return ans
l2=[-1,-2,-3]
print(sumArray(l2))
def sumArray(l1):
    if len(l1)==0:
        return 0
    return l1[0]+sumArray(l1[1:])
l1=[i for i in range(60000,1,-1)]
print(sumArray(l1))    
    