from queue_list import queue_linked_list
from queue_node import queue_node
q = queue_linked_list()
q.enqueue(queue_node(10))
q.enqueue(queue_node(20))
q.enqueue(queue_node(60))
q.enqueue(queue_node(50))
q.enqueue(queue_node(40))
q.enqueue(queue_node(80))
q.enqueue(queue_node(20))

print("Dequeue: ", q.dequeue())

q.enqueue(queue_node(30))

print("Front: ", q.get_front())
print("Size: ", q.size())

q.print_queue()