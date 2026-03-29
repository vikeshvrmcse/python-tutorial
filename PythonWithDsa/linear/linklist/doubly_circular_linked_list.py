class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyCircularLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node
        else:
            last = self.head.prev
            new_node.next = self.head
            new_node.prev = last
            last.next = new_node
            self.head.prev = new_node
            self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node
            return
        last = self.head.prev
        last.next = new_node
        new_node.prev = last
        new_node.next = self.head
        self.head.prev = new_node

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
            temp = temp.next
            if temp == self.head:
                print("Position out of range")
                return
        new_node.next = temp.next
        new_node.prev = temp
        temp.next.prev = new_node
        temp.next = new_node

    def delete_at_beginning(self):
        if not self.head:
            print("List is empty")
            return
        if self.head.next == self.head:
            self.head = None
            return
        last = self.head.prev
        self.head = self.head.next
        self.head.prev = last
        last.next = self.head

    def delete_at_end(self):
        if not self.head:
            print("List is empty")
            return
        if self.head.next == self.head:
            self.head = None
            return
        last = self.head.prev
        last.prev.next = self.head
        self.head.prev = last.prev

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
        for _ in range(position - 1):
            temp = temp.next
            if temp == self.head:
                print("Position out of range")
                return
        temp.prev.next = temp.next
        temp.next.prev = temp.prev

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
            print(temp.data, end=" <-> ")
            temp = temp.next
            if temp == self.head:
                break
        print("(Head)")

# Example Usage
dcll = DoublyCircularLinkedList()
dcll.insert_at_end(10)
dcll.insert_at_end(20)
dcll.insert_at_beginning(5)
dcll.insert_at_position(15, 3)
dcll.display()
dcll.delete_at_position(2)
dcll.display()
print(dcll.search(20))
