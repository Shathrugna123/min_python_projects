
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

node1.next = node2
node2.next = node3

head = node1

# Traverse
current = head
while current is not None:
    print(current.val)
    current = current.next

# Insert at beginning
new_node = Node(5)
new_node.next = head
head = new_node

# Insert at end
new_node_end = Node(40)
current = head

while current.next is not None:
    current = current.next

current.next = new_node_end

# Delete node with value 20
current = head

while current.next is not None and current.next.val != 20:
    current = current.next

if current.next is not None:
    current.next = current.next.next

# Access by index
index = 2
current = head

for i in range(index):
    current = current.next

print(current.val)
