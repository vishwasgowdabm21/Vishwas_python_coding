def rotate(num,k):
    n=len(num)
    k=k%n

    def reverse(left,right):
        while left<right:
            num[left],num[right]=num[right],num[left]
            left+=1
            right-=1

    reverse(0,n-1)

    reverse(0,k-1)

    reverse(k,n-1)

    return num

print(rotate([1,2,3,4,5],1))