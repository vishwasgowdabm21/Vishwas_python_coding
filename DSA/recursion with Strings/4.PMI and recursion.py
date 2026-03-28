def power2(n):
    if (n==1):##base case(1)
        return 2
    smallanswer=power2(n-1)#Assume (2) ->induction hypothesis
    ans=2*smallanswer#(3) Using (2)
    return ans
print(power2(5))
def power2(n):
    if (n==1):##base case(1)
        return 2
    return 2*power2(n-1)
print(power2(5))
