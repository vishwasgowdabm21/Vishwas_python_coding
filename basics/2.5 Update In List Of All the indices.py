def update_in_list(arr, x, index, result):
    if index == len(arr):
        return
    if arr[index] == x:
        result.append(index)
    update_in_list(arr, x, index + 1, result)

# Call
result = []
update_in_list([3, 2, 5, 2, 1, 2], 2, 0, result)
print(result)



