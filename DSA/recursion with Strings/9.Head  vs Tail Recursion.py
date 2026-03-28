def facthead(n):
    if n==0:
        return 1
    smallans=facthead(n-1)
    ans=n*smallans
    return ans
print(facthead(5))


def facttailwrong(n):
    if n==0:
        return 1
    return n*facttailwrong(n-1)
print(facttailwrong(5))


def factTail(n,accumulator=1):
    if n==0:
        return accumulator
    accumulator=accumulator*n
    return factTail(n-1,accumulator)
print(factTail(5))