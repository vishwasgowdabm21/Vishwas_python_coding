def count(n):
    if n>=0 and n<=9:
        return 1
    smallnumber=int(n/10)
    smallAnswer=count(smallnumber)
    ans=1+smallAnswer
    return ans
print(count(2366))
def count(n):
    if n>=0 and n<=9:
        return 1
    return 1+count(n/10)
print(count(235675675666))
