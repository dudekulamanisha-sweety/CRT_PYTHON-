class Node:
    def __init__(self,data):
        self.data=data
        self.next=Node
Node1=Node(10)
Node2=Node(20)
Node.data=30
Node1.next=Node2
Node1.next=Node2
print(Node1.next.data)
