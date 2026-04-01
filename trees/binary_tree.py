
class binary_tree:
  def __init__(self):
    self.root = None
    self.curr_size = 0
  
    
  def insertion(self,node):
    if self.root is None:
      self.root = node
    else:
      current = self.root
      while current:
        if current.data > node.data:
          if current.left is None:
            current.left = node
            break
          current = current.left
        else:
          if current.right is None:
            current.right = node
            break
          current = current.right 
    self.curr_size+=1  
  
  # SEARCH PART where ill search for specific node
  
  def search(self,node):
    return self.search_recursive(self.root,node.data)
  
  def search_recursive(self,node,data):
    if node is None or node.data == data:
      return node
    if data < node.data:
      return self.search_recursive(node.left,data)
    return self.search_recursive(node.right, data)
  
  
  
  # DFS vars
    
  def dfs_inorder(self,node):
    result = []
    self.inorder(self.root,result)
    return result
  
  def inorder(self,node,result):
    if node:
      self.inorder(node.left, result)
      result.append(node.data)
      self.inorder(node.right, result)
      



  # PRINTING 
  def print(self):
    print(self.curr_size)
  
  def print_tree(self,node,level=0):
    if node is None:
      return
    self.print_tree(node.right,level+1)
    print("       " * level + str(node.data))
    self.print_tree(node.left,level+1)
    