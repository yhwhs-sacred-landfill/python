#!/usr/bin/env python3

__all__ = [
    'Stack',
    'Queue',
]

import queue

class Stack(queue.LifoQueue):
    def peek(self, depth=0):
        """ Look at items from the get end. """
        return self.queue[self.qsize()-1-depth]

    def set_top(self, value):
        self.queue[-1] = value


class Queue(queue.Queue):
    def peek(self, depth=0):
        """ Look at items from the get end. """
        return self.queue[depth]

    def set_top(self, value):
        self.queue[0] = value


def test_peek():

    stack = Stack()
    queue = Queue()

    for n in range(10):
        stack.put(n)
        queue.put(n)

    assert stack.peek() == 9
    assert queue.peek() == 0

    assert stack.peek() == stack.get()
    assert queue.peek() == queue.get()

    assert stack.peek() == 8
    assert queue.peek() == 1


def test_set_top():

    stack = Stack()
    queue = Queue()

    for n in range(10):
        stack.put(n)
        queue.put(n)

    stack.set_top(42)
    queue.set_top(42)

    assert stack.peek() == 42
    assert queue.peek() == 42

    assert stack.get() == 42
    assert queue.get() == 42

