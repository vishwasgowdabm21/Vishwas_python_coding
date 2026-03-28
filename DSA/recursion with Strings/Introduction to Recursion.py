def printNumfive(num):
    print(num)
    printNumFour(num-1)
def printNumFour(num):
    print(num)
    printNumThree(num-1)

def printNumThree(num):
    print(num)
    printNumTwo(num-1)

def printNumTwo(num):
    print(num)
    printNumOne(num-1)


def printNumOne(num):
    print(num)
    return 1

printNumfive(5)