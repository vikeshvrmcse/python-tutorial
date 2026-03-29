class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def insert_at_position(self, data, position):
        if position < 1:
            print("Position should be >= 1")
            return
        if position == 1:
            self.insert_at_beginning(data)
            return
        new_node = Node(data)
        temp = self.head
        for _ in range(position - 2):
            if not temp:
                print("Position out of range")
                return
            temp = temp.next
        new_node.next = temp.next
        temp.next = new_node

    def delete_at_beginning(self):
        if not self.head:
            print("List is empty")
            return
        self.head = self.head.next

    def delete_at_end(self):
        if not self.head:
            print("List is empty")
            return
        if not self.head.next:
            self.head = None
            return
        temp = self.head
        while temp.next.next:
            temp = temp.next
        temp.next = None

    def delete_at_position(self, position):
        if position < 1:
            print("Position should be >= 1")
            return
        if not self.head:
            print("List is empty")
            return
        if position == 1:
            self.delete_at_beginning()
            return
        temp = self.head
        for _ in range(position - 2):
            if not temp.next:
                print("Position out of range")
                return
            temp = temp.next
        if not temp.next:
            print("Position out of range")
            return
        temp.next = temp.next.next

    def search(self, key):
        temp = self.head
        position = 1
        while temp:
            if temp.data == key:
                return f"Element found at position {position}"
            temp = temp.next
            position += 1
        return "Element not found"

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

# Example Usage
sll = SinglyLinkedList()
sll.insert_at_end(10)
sll.insert_at_end(20)
sll.insert_at_beginning(5)
sll.insert_at_position(15, 3)
sll.display()
sll.delete_at_position(2)
sll.display()
print(sll.search(20))
