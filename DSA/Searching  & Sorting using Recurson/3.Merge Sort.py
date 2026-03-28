def Merge(l1,s,m,e):

   i = s
   j = m+1
   ans = []

   while(i<=m and j<=e):
      if(l1[i]<l1[j]):
         ans.append(l1[i])
         i+=1
      elif(l1[i]> l1[j]):
         ans.append(l1[j])
         j+=1
      elif(l1[i]==l1[j]):
         ans.append(l1[i])
         ans.append(l1[j])
         i+=1
         j+=1

   while(i<=m):
      ans.append(l1[i])
      i+=1
    
   while(j<=e):
      ans.append(l1[j])
      j+=1

   startOfMyAns = 0
   startOfMyList = s

   while(startOfMyList<=e):
      l1[startOfMyList] = ans[startOfMyAns]
      startOfMyAns+=1
      startOfMyList+=1

   return

def MergeSortHelper(l1,s,e):
   if(s>=e):
      return 
   
   m = s + (e-s)//2
  
   MergeSortHelper(l1,s,m)
   MergeSortHelper(l1,m+1,e)

   Merge(l1,s,m,e)

   return

def MergeSort(l1):
   return MergeSortHelper(l1,0,len(l1)-1)
l1 = [6,5,12,10,9,1]
MergeSort(l1)
print(l1)



def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    # Step 1: Divide
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # Step 2: Conquer (Merge)
    return merge(left, right)

def merge(left, right):
    merged = []
    i = j = 0

    # Compare elements from both halves and merge in sorted order
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Add remaining elements (if any)
    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged

# Example usage
arr = [6, 3, 9, 5, 2, 8, 7, 1]
sorted_arr = merge_sort(arr)
print("Sorted array:", sorted_arr)
