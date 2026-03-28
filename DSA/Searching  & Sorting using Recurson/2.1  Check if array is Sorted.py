def checksorted(l):
    if len(l)==0 or len(l)==1:
        return True
    ans=checksorted(l[1:])
    if (l[0]<l[1]):
        return ans
    else:
        return False

l=[i for i in range(10000,1,-1)]###not suitable for lenthgy array or lists
print(checksorted(l))
def checksorted(l2):
    if len(l)==0 or len(l)==1:
        return True
    if (l[0]<l[1]):
        return checksorted(l2[1:])
    else:
        return False
l=[i for i in range(10000,1,-1)]
print(checksorted(l))