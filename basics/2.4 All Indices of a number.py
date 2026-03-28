def printAllindiceshelper(l1,x,index):
    if len(l1)==index:
        return
    if l1[index]==x:
        print(index)
    printAllindiceshelper(l1,x,index+1)
def printAllindices(l1,x):
    printAllindiceshelper(l1,x,0)
printAllindices([3,2,5,2,1,2],2)
