from nodes_hash_table import hash_node


class linked_list:
  
  def __init__(self):
    self.head = None
  
  
  def __insert__(self,key,data):
    current = self.head
    while current:
      if current.key == key:
        current.data = data
        return
      current
      current = current.next
    new_node = hash_node(key,data)
    new_node.next = self.head
    self.head = new_node
    
    
  def __delete__(self, key):
    current = self.head
    prev = None
    while current:
      if current.key == key:
        if prev:
          prev.next = current.next
        else:
          self.head = current.next
        return True
      prev = current        
      current = current.next
    return False
  
          
  def __search__(self,key):
    current = self.head
    while current:
      if current.key == key:
        return current.data
      current = current.next
    return None   
  
  
class hash_table:
  def __init__(self,size=10):
    self.size = size
    self.buckets = [linked_list() for _ in range(self.size)]
    
  def __hash__(self,key):
    if isinstance(key,str):
      h = 0
      for char in key:
        h = h* 31 + ord(char)
      return h % self.size
    else:
      return key % self.size
  
  def __insert__(self,key,data):
    index = self.__hash__(key)
    self.buckets[index].__insert__(key,data)
  
  def __search__(self, key):
    index = self.__hash__(key)
    return self.buckets[index].__search__(key)
  
  def __delete__(self,key):
    index = self.__hash__(key)
    self.buckets[index].__delete__(key)
  
  def __display__(self):
    for i, bucket in enumerate(self.buckets):
      print(f"Bucket {i}: ", end="")
      current = bucket.head 
      while current:
        print(f"[{current.key}: {current.data}]", end="")
        current = current.next
      print("None")
  
  
  
  
ht = hash_table(size=5)

ht.__insert__("name", "Alice")
ht.__insert__("age", 30)
ht.__insert__("city", "Paris")
ht.__insert__("job", "Engineer")

print(ht.__search__("name"))   # Alice
print(ht.__search__("age"))    # 30

ht.__delete__("age")
print(ht.__search__("age"))    # None

ht.__display__()