from lists.nodes_linked_list import node, double_node
class single_linked_list:
  def __init__(self):
    self.head = None
    self.length = 0
    

  def push(self,node):
    new_node = node
    if not self.head:
      self.head = new_node
      self.length+=1
    else:
      current = self.head
      self.head = new_node
      new_node.next = current
      self.length+=1
      while current.next:
        current = current.next
    
    
  def append(self,node):
    new_node = node
    if not self.head:
      self.head = new_node
      self.length+=1
    else:
      current= self.head
      while current.next:
        current = current.next
      current.next = new_node
      self.length+=1
      
      
  def print_node(self):
    current_node = self.head
    while current_node:
      print(current_node.value,end=" -> ")
      current_node= current_node.next
    print("None")
      
      
  def pop(self):
    if self.head is None:
     return 
    if self.head.next is None:
      print(f"Element poped: {self.head}" )
      self.head = None
      self.length-=1
      return
    current = self.head
    while current.next.next:
        current = current.next
    current.next = None
    print(f"Element poped: {current.next}" )
    self.length-=1
    
    
  def insert_node_at(self,node,position):
    new_node = node
    if self.head is None:
      print(f"Can't add node at index {position} because list is empty")
      return
    if position < 0 and position > self.length:
      print(f"Can't insert node because {position} is overflow")
      return
   
    if position ==0:
      new_node.next = self.head
      self.head = new_node
      
      
    current = self.head
    temp = 1
    while temp < position-1:
      current = current.next
      temp+=1
    new_node.next = current.next
    current.next = new_node        
    self.length+=1
    
        
  def delete_node_at(self, position):
    if self.head is None:
      print(f"Can't delete node at index {position} because list is empty")
      return
    if position < 0 and position > self.length:
      print(f"Can't delete node because {position} is overflow")
      return
    current = self.head
    temp = 1
    while current:
      current = current.next
      if temp < position-1:
        current.next = current.next.next    
        temp+=1
    self.length-=1  
    
    
  def search_node(self):
    temp = 0
    print(self.head.value)
    if self.head is None:
      print("List empty")
      return
    print("Search node by value or position(1-value,2-position)")
    choice = int(input("Choice(1,2): "))
    if choice != 1 and choice != 2:
      print("Invalid input")
    if choice == 1:
      value = int(input("Which value would you like to look for? "))
      current = self.head
      while current:
        if value == current.value:
          print(f"Value found at index {temp}")      
          return
        current = current.next
        if current == None:
          print("Value doesnt exists in the list")
        temp+=1
    if choice == 2:
        index = 0
        position = int(input("Which position would you like to look for? "))
        current = self.head
        while current:
          if position < 0 and position > self.length:
            print(f"{position} overflos")
          if position == index:
            print(f"Node at position {position} has value {current.value}")
          current = current.next
          index+=1
           
class double_linked_list:
  def __init__(self):
    self.head = None
    self.length = 1
    
    
  def push(self,node):
    new_node = node
    if self.head is None:
      self.head = new_node
      new_node.prev = None
      new_node.next = None
    else:
      current = self.head
      self.head = new_node
      current.prev = new_node
      new_node.prev = None
      new_node.next = current
      while current:
        current = current.next
      self.length+=1
  
  
  def append(self,node):
    new_node = node
    if self.head is None:
      self.head = new_node
    else:
      current = self.head
      while current.next:
        current = current.next
      current.next = new_node
      new_node.prev = current
      new_node.next = None
      self.length+=1  
  
  
  def pop(self):
   if self.head is None:
     return
   else:
    current = self.head
    while current.next.next:
       current = current.next
    current.next = None
    self.length-=1


  def insert_node_at(self, node, position):
    new_node = node

    if position < 0 or position > self.length:
        print(f"Overflow position for index {position}")
        return

    # Case 1: insert at head
    if position == 0:
        new_node.next = self.head
        new_node.prev = None
        if self.head:
            self.head.prev = new_node
        self.head = new_node
        self.length += 1
        return

    current = self.head

    for _ in range(position - 1):
        current = current.next

    new_node.next = current.next
    new_node.prev = current

    if current.next:
        current.next.prev = new_node   

    current.next = new_node

    self.length += 1
  
  
  def delete_node_at(self, position):
      if self.head is None:
          print(f"Can't delete node at index {position} because list is empty")
          return

      if position < 0 or position >= self.length:
          print(f"Can't delete node because {position} is overflow")
          return

      current = self.head
      temp = 0

      # deleting head
      if position == 0:
          self.head = self.head.next
          if self.head:
              self.head.prev = None
          self.length -= 1
          return

      while current:
          if temp == position:
              if current.prev:
                  current.prev.next = current.next
              if current.next:
                  current.next.prev = current.prev
              break

          current = current.next
          temp += 1

      self.length -= 1
    
      
  def search_node(self,value,position):
    pass


  def print_node(self):
    current_node = self.head
    while current_node:
      print(current_node.value,end=" -> ")
      current_node= current_node.next
    print("None")
     