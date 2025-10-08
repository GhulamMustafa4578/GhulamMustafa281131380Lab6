# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None

from node import Node
class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def insert(self, index, data):
        new_node = Node(data)
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            return

        current = self.head
        prev = None
        count = 0

        while current and count < index:
            prev = current
            current = current.next
            count += 1

        if count == index:
            prev.next = new_node
            new_node.next = current
        else:
            print("Index out of bounds")


    def pop(self, index=None):
        if not self.head:
            print("List is empty.")
            return None

        # Case 1: Remove head
        if index == 0:
            value = self.head.data
            self.head = self.head.next
            return value

        # Case 2: Remove from end
        if index is None:
            prev = None
            current = self.head
            while current.next:
                prev = current
                current = current.next
            value = current.data
#             if prev:
#                 prev.next = None
#             else:
#                 self.head = None
            return value

        # Case 3: Remove specific index
        current = self.head
        count = 0
        prev = None
        while current and count < index:
            prev = current
            current = current.next
            count += 1

#         if not current:
#             print("Index out of range.")
#             return None

        value = current.data
        prev.next = current.next
        return value

    def search(self, data):
        current = self.head
        index = 0

        while current:
            if current.data == data:
                return index
            current = current.next
            index += 1

        return -1


    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# ------------------------------
# Testing Section
# ------------------------------
if __name__ == "__main__":
    linked_list = SinglyLinkedList()

    
    linked_list.append(10)
    linked_list.append(20)
    linked_list.append(30)
    linked_list.display()

    
    linked_list.insert(1, 15)
    linked_list.display()

    
    linked_list.pop()
    linked_list.display()

    linked_list.pop(0)
    linked_list.display()


    pos = linked_list.search(20)
    print("Found at index:", pos)
