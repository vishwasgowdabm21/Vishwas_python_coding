def printnto1(n):
    if n<=0:
        return
    print(n)
    printnto1(n-1) 
printnto1(5)
def printnto1(n):
    if n<=1:
        return [1]
    return [n]+printnto1(n-1)
print(printnto1(5))