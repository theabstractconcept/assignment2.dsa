class DynamicArray:
    def __init__(self, capacity=2):
        self.capacity = capacity
        self.size = 0
        self.array = [None] * self.capacity

    def append(self, x):
        if self.size == self.capacity:
            print(f"--- Resizing: Capacity doubled from {self.capacity} to {self.capacity * 2} ---")
            self._resize(2 * self.capacity)
        
        self.array[self.size] = x
        self.size += 1

    def _resize(self, new_capacity):
        new_arr = [None] * new_capacity
        for i in range(self.size):
            new_arr[i] = self.array[i]
        self.array = new_arr
        self.capacity = new_capacity

    def pop(self):
        if self.size == 0: return None
        val = self.array[self.size - 1]
        self.array[self.size - 1] = None
        self.size -= 1
        return val

    def __str__(self):
        return str([self.array[i] for i in range(self.size)])


da = DynamicArray(2)
print("Appending 10 items:")
for i in range(1, 11):
    da.append(i)
    print(f"Size: {da.size}, Capacity: {da.capacity}, Array: {da}")

print("\nPopping 3 items:")
for _ in range(3):
    print(f"Popped: {da.pop()}, New Array: {da}")
    
    
    
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None 

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, x):
        new_node = Node(x)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, x):
        new_node = Node(x)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def delete_by_value(self, x):
        curr = self.head
        if curr and curr.data == x:
            self.head = curr.next
            return
        prev = None
        while curr and curr.data != x:
            prev = curr
            curr = curr.next
        if curr:
            prev.next = curr.next

    def traverse(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        print(" -> ".join(elements) if elements else "Empty List")


class DoublyLinkedList(SinglyLinkedList):
    def insert_after_node(self, target, x):
        curr = self.head
        while curr and curr.data != target:
            curr = curr.next
        if curr:
            new_node = Node(x)
            new_node.next = curr.next
            new_node.prev = curr
            if curr.next:
                curr.next.prev = new_node
            curr.next = new_node

    def delete_at_position(self, pos): 
        if not self.head: return
        curr = self.head
        if pos == 0:
            self.head = curr.next
            if self.head: self.head.prev = None
            return
        for _ in range(pos):
            if curr: curr = curr.next
        if curr:
            if curr.next: curr.next.prev = curr.prev
            if curr.prev: curr.prev.next = curr.next
            
        
class Stack:
    def __init__(self):
        self.storage = SinglyLinkedList()

    def push(self, x):
        self.storage.insert_at_beginning(x)

    def pop(self):
        if not self.storage.head: return None
        val = self.storage.head.data
        self.storage.head = self.storage.head.next
        return val

    def peek(self):
        return self.storage.head.data if self.storage.head else None

    def is_empty(self):
        return self.storage.head is None

class Queue:
    def __init__(self):
        self.head = None
        self.tail = None

    def enqueue(self, x):
        new_node = Node(x)
        if not self.tail:
            self.head = self.tail = new_node
            return
        self.tail.next = new_node
        self.tail = new_node

    def dequeue(self):
        if not self.head: return None
        val = self.head.data
        self.head = self.head.next
        if not self.head: self.tail = None
        return val


def is_balanced(expr):
    s = Stack()
    pairs = {')': '(', '}': '{', ']': '['}
    
    for char in expr:
        if char in "({[":
            s.push(char)
        elif char in ")}]":
            if s.is_empty() or s.pop() != pairs[char]:
                return False
    return s.is_empty()


test_expressions = ["([])", "([)]", "(((", ""]
for e in test_expressions:
    print(f"'{e}' -> {'Balanced' if is_balanced(e) else 'Not balanced'}")