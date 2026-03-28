def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    last = fibonacci(n - 1)
    second = fibonacci(n - 2)
    ans = last + second
    return ans

print(fibonacci(5))

def fibonacci(n):
    if n==0:
        return 0
    if n==1:
        return 1
    return fibonacci(n-1)+fibonacci(n-2)
print(fibonacci(5))
