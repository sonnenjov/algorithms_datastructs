arr = [7,9,4,1,3,2]



def __merge_sort__(arr):
 if len(arr) > 1:
    middle = len(arr) // 2
    L = arr[:middle]
    R = arr[middle:]


    __merge_sort__(L)
    __merge_sort__(R)
    i = j = k = 0
    
    while i < len(L) and j < len(R):
      if L[i] < R[j]:
        arr[k] = L[i]
        i+=1
      else:
        arr[k] = R[j]
        j+=1
      k+=1
    
    while i < len(L):
      arr[k] = L[i]
      i+=1
      k+=1
      
    while j < len(R):
      arr[k] = R[j]
      j+=1
      k+=1
      
    
    
def main():
  print(arr)
  __merge_sort__(arr)
  print(arr)



if __name__ == "__main__":
  main()
  