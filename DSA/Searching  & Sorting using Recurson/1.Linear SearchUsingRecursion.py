import sys
sys.setrecursionlimit(100000)
def linearSearchUsingRecursion(l1,x,index):
    if(len(l1)==index):
        return False
    ansfromrecursion=linearSearchUsingRecursion(l1,x,index+1)

    # if ansfromrecursion==True:
    #     return True
    return  l1[index]==x or ansfromrecursion
    #     return index
    
    # return False
ans=linearSearchUsingRecursion([1,4,3,2,6,5,8],2,0)
print(ans)


def linearSearchUsingRecursionBetter(l1,x,index):
    if(len(l1)==index):
        return False
    
    if (l1[index]==x):
        return True

    return linearSearchUsingRecursionBetter(l1,x,index+1)

# ans=linearSearchUsingRecursionBetter([1,4,3,2,6,5,8],2,0)
# print(ans)
l1=[i for i in range(10000,1,-1)]
ans=linearSearchUsingRecursionBetter(l1,10,0)
print(ans)