def count_sort(arr):
  if not arr:
    return []
  
  n = len(arr)
  maxval = max(arr)
  
  cnt_arr = [0] * (maxval + 1)
  
  for v in arr:
    cnt_arr[v] +=1
    
    
  for i in range(1,maxval+1):
    cnt_arr[i] += cnt_arr[i -1]
    
    
    
  ans = [0] * n
  
  for i in range(n-1,-1,-1):
    v = arr[i]
    ans[cnt_arr[v]-1] = v
    cnt_arr[v] -= 1
    
  return ans



arr = [3,3,0,3,1,3,14,7,0,8]

print(count_sort(arr))