def printnum(num):
    print(num)
    if(num==1):
        return -1
    printnum(num-1)
printnum(5)