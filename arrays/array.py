length = int(input("Velicina niza: "))
array_struct = [0] * length
for i in range(0,length):
  array_struct[i] = int(input(f"Element {i}: "))
  
  
for i in range(0,length):
  print(array_struct[i])
  
  