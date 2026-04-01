class queue_linked_list:
  def __init__(self):
    self.front = None
    self.rear = None
    self.curr_size = 0
    
  def enqueue(self, node):
    new_node = node
    if self.is_empty():
      self.front = self.rear = new_node
 
    else:
      self.rear.next = new_node
      self.rear = new_node
    self.curr_size+=1
  def dequeue(self):
    if self.is_empty():
      print("Queue underflow")
      return -1
    removed = self.front.data
    self.front = self.front.next
    if self.front == None:
      self.rear = None  

    self.curr_size-=1
    return removed
  
  
  def is_empty(self):
    return self.front is None
  
  def get_front(self):
    if self.is_empty():
      print("Queue is empty")
      return -1
    return self.front.data
  
  def size(self):
    return self.curr_size
  
  def print_queue(self):
    if self.front is None:
      print("Queue is empty")
    current = self.front
    while current:
      print(f"[{current.data}] ",end=" ")
      current= current.next