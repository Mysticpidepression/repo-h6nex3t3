"""Custom data structure implementations."""

from typing import Any, Optional, List


class Stack:
    """A stack (LIFO) data structure."""

    def __init__(self):
        self._items: List[Any] = []

    def push(self, item: Any) -> None:
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self) -> Any:
        """Remove and return the top item."""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Check if the stack is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the stack."""
        return len(self._items)


class Queue:
    """A queue (FIFO) data structure."""

    def __init__(self):
        self._items: List[Any] = []

    def enqueue(self, item: Any) -> None:
        """Add an item to the end of the queue."""
        self._items.append(item)

    def dequeue(self) -> Any:
        """Remove and return the front item."""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.pop(0)

    def front(self) -> Any:
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        """Check if the queue is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the queue."""
        return len(self._items)


class LinkedListNode:
    """A node in a singly linked list."""

    def __init__(self, data: Any, next_node: Optional["LinkedListNode"] = None):
        self.data = data
        self.next = next_node


class LinkedList:
    """A singly linked list."""

    def __init__(self):
        self._head: Optional[LinkedListNode] = None
        self._size: int = 0

    def prepend(self, data: Any) -> None:
        """Add an element to the beginning of the list."""
        self._head = LinkedListNode(data, self._head)
        self._size += 1

    def append(self, data: Any) -> None:
        """Add an element to the end of the list."""
        new_node = LinkedListNode(data)
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def delete(self, data: Any) -> bool:
        """Delete the first occurrence of data. Returns True if found."""
        if self._head is None:
            return False
        if self._head.data == data:
            self._head = self._head.next
            self._size -= 1
            return True
        current = self._head
        while current.next is not None:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def find(self, data: Any) -> bool:
        """Check if data exists in the list."""
        current = self._head
        while current is not None:
            if current.data == data:
                return True
            current = current.next
        return False

    def to_list(self) -> List[Any]:
        """Convert the linked list to a Python list."""
        result = []
        current = self._head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def size(self) -> int:
        """Return the number of elements."""
        return self._size

    def is_empty(self) -> bool:
        """Check if the list is empty."""
        return self._size == 0


class BinarySearchTree:
    """A binary search tree."""

    class _Node:
        def __init__(self, key: Any):
            self.key = key
            self.left: Optional["BinarySearchTree._Node"] = None
            self.right: Optional["BinarySearchTree._Node"] = None

    def __init__(self):
        self._root: Optional[BinarySearchTree._Node] = None
        self._size: int = 0

    def insert(self, key: Any) -> None:
        """Insert a key into the BST."""
        self._root = self._insert_recursive(self._root, key)

    def _insert_recursive(self, node: Optional["BinarySearchTree._Node"], key: Any) -> "BinarySearchTree._Node":
        if node is None:
            self._size += 1
            return self._Node(key)
        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        return node

    def search(self, key: Any) -> bool:
        """Search for a key in the BST."""
        return self._search_recursive(self._root, key)

    def _search_recursive(self, node: Optional["BinarySearchTree._Node"], key: Any) -> bool:
        if node is None:
            return False
        if key == node.key:
            return True
        if key < node.key:
            return self._search_recursive(node.left, key)
        return self._search_recursive(node.right, key)

    def inorder(self) -> List[Any]:
        """Return the keys in sorted order."""
        result: List[Any] = []
        self._inorder_recursive(self._root, result)
        return result

    def _inorder_recursive(self, node: Optional["BinarySearchTree._Node"], result: List[Any]) -> None:
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    def size(self) -> int:
        """Return the number of keys."""
        return self._size

    def is_empty(self) -> bool:
        """Check if the tree is empty."""
        return self._size == 0

    def min_value(self) -> Any:
        """Return the minimum key."""
        if self._root is None:
            raise ValueError("Tree is empty")
        current = self._root
        while current.left is not None:
            current = current.left
        return current.key

    def max_value(self) -> Any:
        """Return the maximum key."""
        if self._root is None:
            raise ValueError("Tree is empty")
        current = self._root
        while current.right is not None:
            current = current.right
        return current.key
