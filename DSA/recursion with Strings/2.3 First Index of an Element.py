def firstindex(l,x):
    if (len(l)==0):
        return -1
    if (l[0]==x):
        return 0
    ansFromRecursion=firstindex(l[1:],x)

    if ansFromRecursion==-1:
        return ansFromRecursion
    else:
        return ansFromRecursion +1
print(firstindex([3,2,5,2,8,2,1],7))