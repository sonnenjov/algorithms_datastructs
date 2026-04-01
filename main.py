


# LINKED LISTS \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\

from lists.linked_lists import single_linked_list, double_linked_list 
from lists.nodes_linked_list import node
# new_list = single_linked_list()
# new_list.append(node(2))
# new_list.append(node(3))
# new_list.append(node(4))
# new_list.append(node(5))
# new_list.push(node(7))
# new_list.push(node(1))
# new_list.pop()
# # new_list.insert_node_at(node(9),3)
# new_list.delete_node_at(3)
# new_list.search_node()
# print("List: ",end=" ")
# new_list.print_node()
# print(f"List length: {new_list.length}")


# new_double_list = double_linked_list()
# new_double_list.push(node(2))
# new_double_list.push(node(3))
# new_double_list.push(node(4))
# new_double_list.push(node(5))
# new_double_list.append(node(1))
# new_double_list.append(node(0))
# new_double_list.pop()
# new_double_list.pop()
# new_double_list.pop()
# new_double_list.insert_node_at(node(5), 3)
# new_double_list.delete_node_at(0)

# print("List: ", end=" ")
# new_double_list.print_node()
# print(f"List length: {new_double_list.length}")





# bin trees \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\


from trees.binary_tree import binary_tree
from trees.binary_node import binary_node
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
