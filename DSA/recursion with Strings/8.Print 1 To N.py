def prin1toN(n):
    if n<=0:
        return 
    prin1toN(n-1)
    print(n)
prin1toN(5)
def prin1toN(n):
    if n<=1:
        return [1]
    return  prin1toN(n-1) +[n]
print(prin1toN(8))