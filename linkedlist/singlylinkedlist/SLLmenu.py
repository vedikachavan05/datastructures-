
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

        # insert at specific pos function
        def insert(self, new_node, pos):
            if pos < 1:
                print("invalid position")  # for invalid position
                return

            if pos == 1:
                new_node.next = self.head
                self.head = new_node  # for inserting a node at first position
                return

            temp = self.head
            p = 1

            while p != pos - 1 and temp is not None:
                temp = temp.next  # Looping till pos-1 we ave insert before target
                p += 1

            if temp == None:
                print("invalid position")  # if inserting is invalid
                return None

            # inserting node at specific pos
            new_node.next = temp.next
            temp.next = new_node

        def middle(self):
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
                for _ in range(middle_index):  # traversing the loop until middle value
                    temp = temp.next
                return temp.data

        # delete function for list
        def delete(self, val):
            if self.head == None:
                return None

            if self.head.data == val:  # checking if first node has to be deleted
                self.head=self.head.next #updating the head
                return self.head


            temp = self.head
            while temp and temp.next:
                if temp.next.data == val:
                    # skip the target node
                    temp.next = temp.next.next
                    return self.head  # node found and deleted
                temp = temp.next

            return self.head

        # reverse function for list
        def reverse(self):
            prev = None
            current = self.head

            while current:
                next_node = current.next
                current.next = prev
                prev = current  # reversing here
                current = next_node

            self.head = prev  # to save the reverse list
            return prev

        # sum of two consecutive pairs
        def sumOfConsecutivePairs(self):
            result = []
            current = self.head
            while current and current.next:
                    pair_sum = current.data + current.next.data
                    result.append(pair_sum)
                    current=current.next #move to next node 
              
            return result

    list1 = LinkedList()
    n1 = Node(10)
    n2 = Node(20)
    n3 = Node(30)
    n4 = Node(40)
    n5 = Node(50)

    list1.append(n1)
    list1.append(n2)
    list1.append(n3)
    list1.append(n4)
    list1.append(n5)

    print("list after appending:")
    list1.print_list()

    list1.insert(Node(80), 4)
    print("list after inserting:")
    list1.print_list()

    print("the middle value is ", list1.middle())
    print("list after deleteing the node:")
    list1.delete(30)
    list1.print_list()

    print("list after reversing the node:")
    list1.reverse()
    list1.print_list()

    print("the sum of consecutive pairs is :")
    print(list1.sumOfConsecutivePairs())
solution()
    