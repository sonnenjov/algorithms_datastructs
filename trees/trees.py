from binary_tree import binary_tree
from binary_node import binary_node
from algorithms.heap import heap_sort
bt = binary_tree()


bt.insertion(binary_node(10))
bt.insertion(binary_node(7))
bt.insertion(binary_node(3))
bt.insertion(binary_node(20))
bt.insertion(binary_node(30))
bt.insertion(binary_node(40))
bt.insertion(binary_node(33))
bt.insertion(binary_node(23))
bt.insertion(binary_node(2))
bt.insertion(binary_node(4))


bt.print_tree(bt.root)
inorder_dfs_tree = bt.dfs_inorder(bt.root)
heap_sort(inorder_dfs_tree)
print(inorder_dfs_tree)