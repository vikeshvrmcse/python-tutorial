class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class CircularLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = new_node
            new_node.next = self.head
            self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
            return
        temp = self.head
        while temp.next != self.head:
            temp = temp.next
        temp.next = new_node
        new_node.next = self.head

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
            if temp.next == self.head:
                print("Position out of range")
                return
            temp = temp.next
        new_node.next = temp.next
        temp.next = new_node

    def delete_at_beginning(self):
        if not self.head:
            print("List is empty")
            return
        temp = self.head
        while temp.next != self.head:
            temp = temp.next
        if self.head == self.head.next:
            self.head = None
        else:
            temp.next = self.head.next
            self.head = self.head.next

    def delete_at_end(self):
        if not self.head:
            print("List is empty")
            return
        temp = self.head
        prev = None
        while temp.next != self.head:
            prev = temp
            temp = temp.next
        if prev:
            prev.next = self.head
        else:
            self.head = None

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
        prev = None
        for _ in range(position - 1):
            prev = temp
            temp = temp.next
            if temp == self.head:
                print("Position out of range")
                return
        prev.next = temp.next

    def search(self, key):
        temp = self.head
        position = 1
        if not self.head:
            return "List is empty"
        while True:
            if temp.data == key:
                return f"Element found at position {position}"
            temp = temp.next
            position += 1
            if temp == self.head:
                break
        return "Element not found"

    def display(self):
        if not self.head:
            print("List is empty")
            return
        temp = self.head
        while True:
            print(temp.data, end=" -> ")
            temp = temp.next
            if temp == self.head:
                break
        print("(Head)")

# Example Usage
cll = CircularLinkedList()
cll.insert_at_end(10)
cll.insert_at_end(20)
cll.insert_at_beginning(5)
cll.insert_at_position(15, 3)
cll.display()
cll.delete_at_position(2)
cll.display()
print(cll.search(20))
