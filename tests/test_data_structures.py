"""Comprehensive tests for data_structures module."""

import pytest
from mylib.data_structures import Stack, Queue, LinkedList, BinarySearchTree


class TestStack:
    def test_new_stack_is_empty(self):
        s = Stack()
        assert s.is_empty() is True
        assert s.size() == 0

    def test_push_single_item(self):
        s = Stack()
        s.push(42)
        assert s.is_empty() is False
        assert s.size() == 1

    def test_push_multiple_items(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.size() == 3

    def test_pop_returns_last_pushed(self):
        s = Stack()
        s.push("a")
        s.push("b")
        assert s.pop() == "b"
        assert s.pop() == "a"

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="Pop from empty stack"):
            s.pop()

    def test_peek_returns_top_without_removing(self):
        s = Stack()
        s.push(10)
        s.push(20)
        assert s.peek() == 20
        assert s.size() == 2

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="Peek at empty stack"):
            s.peek()

    def test_push_pop_interleaved(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.pop() == 2
        s.push(3)
        assert s.pop() == 3
        assert s.pop() == 1
        assert s.is_empty() is True


class TestQueue:
    def test_new_queue_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        assert q.size() == 0

    def test_enqueue_single_item(self):
        q = Queue()
        q.enqueue("x")
        assert q.is_empty() is False
        assert q.size() == 1

    def test_enqueue_multiple_items(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.size() == 3

    def test_dequeue_returns_first_enqueued(self):
        q = Queue()
        q.enqueue("first")
        q.enqueue("second")
        assert q.dequeue() == "first"
        assert q.dequeue() == "second"

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="Dequeue from empty queue"):
            q.dequeue()

    def test_front_returns_first_without_removing(self):
        q = Queue()
        q.enqueue(10)
        q.enqueue(20)
        assert q.front() == 10
        assert q.size() == 2

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="Front of empty queue"):
            q.front()

    def test_fifo_order(self):
        q = Queue()
        for i in range(5):
            q.enqueue(i)
        for i in range(5):
            assert q.dequeue() == i
        assert q.is_empty() is True


class TestLinkedList:
    def test_new_list_is_empty(self):
        ll = LinkedList()
        assert ll.is_empty() is True
        assert ll.size() == 0
        assert ll.to_list() == []

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(3)
        ll.prepend(2)
        ll.prepend(1)
        assert ll.to_list() == [1, 2, 3]
        assert ll.size() == 3

    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]
        assert ll.size() == 3

    def test_append_to_empty(self):
        ll = LinkedList()
        ll.append(42)
        assert ll.to_list() == [42]

    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(1) is True
        assert ll.to_list() == [2, 3]
        assert ll.size() == 2

    def test_delete_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(2) is True
        assert ll.to_list() == [1, 3]

    def test_delete_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(3) is True
        assert ll.to_list() == [1, 2]

    def test_delete_nonexistent(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.delete(99) is False
        assert ll.size() == 2

    def test_delete_from_empty(self):
        ll = LinkedList()
        assert ll.delete(1) is False

    def test_find_existing(self):
        ll = LinkedList()
        ll.append("a")
        ll.append("b")
        ll.append("c")
        assert ll.find("b") is True

    def test_find_nonexistent(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.find(99) is False

    def test_find_in_empty(self):
        ll = LinkedList()
        assert ll.find(1) is False


class TestBinarySearchTree:
    def test_new_tree_is_empty(self):
        bst = BinarySearchTree()
        assert bst.is_empty() is True
        assert bst.size() == 0

    def test_insert_single(self):
        bst = BinarySearchTree()
        bst.insert(10)
        assert bst.size() == 1
        assert bst.is_empty() is False

    def test_insert_multiple(self):
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst.insert(7)
        bst.insert(1)
        bst.insert(4)
        assert bst.size() == 5

    def test_insert_duplicate_ignored(self):
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(5)
        assert bst.size() == 1

    def test_search_existing(self):
        bst = BinarySearchTree()
        bst.insert(10)
        bst.insert(5)
        bst.insert(15)
        assert bst.search(10) is True
        assert bst.search(5) is True
        assert bst.search(15) is True

    def test_search_nonexistent(self):
        bst = BinarySearchTree()
        bst.insert(10)
        assert bst.search(99) is False

    def test_search_empty_tree(self):
        bst = BinarySearchTree()
        assert bst.search(1) is False

    def test_inorder_traversal(self):
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst.insert(7)
        bst.insert(1)
        bst.insert(4)
        assert bst.inorder() == [1, 3, 4, 5, 7]

    def test_inorder_empty(self):
        bst = BinarySearchTree()
        assert bst.inorder() == []

    def test_min_value(self):
        bst = BinarySearchTree()
        bst.insert(10)
        bst.insert(5)
        bst.insert(15)
        bst.insert(2)
        assert bst.min_value() == 2

    def test_min_value_empty_raises(self):
        bst = BinarySearchTree()
        with pytest.raises(ValueError, match="Tree is empty"):
            bst.min_value()

    def test_max_value(self):
        bst = BinarySearchTree()
        bst.insert(10)
        bst.insert(5)
        bst.insert(15)
        bst.insert(20)
        assert bst.max_value() == 20

    def test_max_value_empty_raises(self):
        bst = BinarySearchTree()
        with pytest.raises(ValueError, match="Tree is empty"):
            bst.max_value()

    def test_single_node_min_max(self):
        bst = BinarySearchTree()
        bst.insert(42)
        assert bst.min_value() == 42
        assert bst.max_value() == 42
