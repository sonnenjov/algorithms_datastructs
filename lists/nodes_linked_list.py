class node:
  def __init__(self, value, next_node=None):
    self.value = value
    self.next = next_node
    
    
  def __repr__(self):
    return f"Node({self.value})"
  
  
  
  
  
  
  
  
  
class double_node:
  def __init__(self, value):
    self.value = value
    self.next = None
    self.prev = None
    
  def __repr__(self):
    return f"double_node({self.value})"
  
  