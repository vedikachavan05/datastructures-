
class Node:
    def __init__(self,val):
        self.data=val
        self.next=None
class Linkedlist:
     def __init__(self):
        self.head=None
     def append(self,new_node):
      if(self.head==None):
        self.head=new_node
      else:
        temp=self.head
        while(temp.next):
            temp=temp.next
        temp.next=new_node #appending new node

     def insert(self,new_node,pos):
        temp=self.head
        if pos== 1:#inserting at first position 
            new_node.next=self.head
            self.head=new_node
        else:
            p=1
        
            while(p!=pos-1 and temp.next!= None):
                temp=temp.next
                p+=1

            new_node.next=temp.next
            temp.next=new_node
            return 

     def print(self):
        temp=self.head
        while temp:
            print(temp.data)
            temp=temp.next
list1=Linkedlist()
n1=Node(10)
n2=Node(20)
n3=Node(30)
list1.append(n1)
list1.append(n2)
list1.append(n3)
list1.append(Node(40))

list1.print()
print("new list after inserting ")
list1.insert(Node(100),1)
print("new list after inserting at last")
list1.insert(Node(55),6)
list1.print()
list1.insert(Node(89),9)
