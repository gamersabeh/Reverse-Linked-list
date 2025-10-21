class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

l = LinkedList()
new_node_one = Node(1)
new_node_two = Node(2)
new_node_three = Node(3)
new_node_four = Node(4)
new_node_five = Node(5)

l.head = new_node_one
new_node_one.next = new_node_two
new_node_two.next = new_node_three
new_node_three.next = new_node_four
new_node_four.next = new_node_five

current = l.head
print("The linked list is: ",current.data," -> ",end=" ")
while current.next is not None:
    current = current.next
    print(current.data, end=" -> " if current.next else "")

current = l.head
prev = None 

while current is not None :
    temp = current.next
    current.next = prev
    prev = current
    current = temp

l.head = prev 
current = l.head 
print ("\n the reversed linked list is " ,current.data,"->" ,end = " ")

while current.next is not None :
    current = current.next
    print(current.data, "->",end = "->" if current.next else "")
