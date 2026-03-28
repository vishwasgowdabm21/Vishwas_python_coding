def return_subsequence(arr):
    if (arr==''):
        ans=['']
        return ans
    sa=return_subsequence(arr[1:])
    my_char=arr[0]
    ans=[]
    ans.extend(sa)

    for i in sa:
        ans.append(my_char+i)

    return ans
print(return_subsequence('abc'))



