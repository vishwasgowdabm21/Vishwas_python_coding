def BinarySearchusingrecursionHelper(arr,target,s,e):
    if (s>e):
        return False
    
    mid=s+(e-s)//2
    

    if(arr[mid]==target):
        return True

    if (target>arr[mid]):
        return BinarySearchusingrecursionHelper(arr,target,mid+1,e)

    return BinarySearchusingrecursionHelper(arr,target,s,mid-1)
    # return BinarySearchusingrecursionHelper(arr,target,mid+1,e)

def BinarySearchusingrecursion(arr,target):
    return BinarySearchusingrecursionHelper(arr,target,0,len(arr)-1)
arr=[i for i in range(10000)]
target=1000000
print(BinarySearchusingrecursion(arr,target))