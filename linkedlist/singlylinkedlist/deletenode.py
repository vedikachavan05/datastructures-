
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

     def delete(self,val):
      temp=self.head
      while(temp):
        if(temp.data==val):
          break
        else:
          prev=temp
          temp=temp.next   
      if(temp==None):
        print("value not found in list")     
        return 
      prev.next=temp.next
      temp=None

      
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
list1.delete(20)
list1.print()
list1.delete(50)
list1.print()
list1.delete(40)
list1.print()

        
