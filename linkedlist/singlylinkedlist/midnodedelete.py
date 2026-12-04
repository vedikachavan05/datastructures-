
def solution():
    class Node:
        def __init__(self, data):
            self.data = data
            self.next = None

    class LinkedList:
        def __init__(self):
            self.head = None

        # append function
        def append(self, new_node):
            if self.head == None:
                self.head = new_node
            else:
                temp = self.head
                while temp.next:
                    temp = temp.next  # appending new node
                temp.next = new_node

        # traverse and print function
        def print_list(self):
            temp = self.head
            while temp:
                print(temp.data, end=" ")  # printing list
                temp = temp.next
            print()

        
        def middle(self):
            prev=None
            if self.head == None:
                print("list is empty")
                return
            else:
                length = 0
                temp = self.head
                while temp:
                    length += 1  # calculating the length
                    temp = temp.next

                middle_index = length // 2

                temp = self.head
                for _ in range(middle_index):
                    prev=temp  # traversing the loop until middle value
                    temp = temp.next
                print("middle node" ,temp.data);
                prev.next=temp.next
                temp=None
                
               

    
    list1 = LinkedList()
    n1 = Node(10)
    n2 = Node(20)
    n3 = Node(30)
    n4 = Node(40)
    n5 = Node(50)
    n6=Node(60)

    list1.append(n1)
    list1.append(n2)
    list1.append(n3)
    list1.append(n4)
    list1.append(n5)
    list1.append(n6)
    print("list after appending:")
    list1.print_list()

    print("after deleteing the middle node:")
    list1.middle()
    list1.print_list()

solution()