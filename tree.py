#!/usr/bin/python3

from dataclasses import dataclass

@dataclass
class Node:

    value: int
    left: object = None
    right: object = None
    parent: object = None


class Tree:

    def __init__(self, values = (), show_edges = True):

        self.root = None
        self.show_edges = show_edges

        for value in values:
            node = Node(value)
            self.add(node)

    def add(self, node):

        if not isinstance(node, Node):
            node = Node(value = node)

        if self.root is None:
            self.root = node
            return

        curr = self.root

        while True:

            if node.value <= curr.value:

                if curr.left is None:
                    curr.left = node
                    node.parent = curr
                    return
                else:
                    curr = curr.left

            elif node.value > curr.value:

                if curr.right is None:
                    curr.right = node
                    node.parent = curr
                    return
                else:
                    curr = curr.right

            else:
                raise ValueError(f"What")


    def get_least(self, node = None):
        node = self.root if node is None else node
        while node.left is not None:
            node = node.left
        return node

    def get_greatest(self, node = None):
        node = self.root if node is None else node
        while node.right is not None:
            node = node.right
        return node

    def descendants(self, node):

        # left
        if node.left is not None:
            yield from self.descendants(node.left)

        # middle
        yield node

        # right
        if node.right is not None:
            yield from self.descendants(node.right)

    def __iter__(self):
        """ Iterate over nodes in sorted order. """
        yield from self.descendants(self.root)

    @property
    def values(self):
        return [node.value for node in self]

    def __len__(self):
        return len(self.to_list())

    def __repr__(self):
        return self._repr_at_level(node = self.root, level = 0, prefix = 'root: ')


    def _repr_at_level(self, node, level, prefix):

        ret = self._format_line(node.value, level, prefix)

        if node.left is None and node.right is None:
            return ret

        if node.right is not None:
            newline1 = self._repr_at_level(node.right, level = level + 1, prefix = 'R: ')
        else:
            newline1 = self._format_line('none', level+1, 'R: ')

        if node.left is not None:
            newline2 = self._repr_at_level(node.left, level = level + 1, prefix = 'L: ')
        else:
            newline2 = self._format_line('none', level+1, 'L: ')

        if self.show_edges:
            edge_up = self._format_line('/',  level, ' '*len(ret.strip()))
            edge_dn = self._format_line('\\', level, ' '*len(ret.strip()))
        else:
            edge_up = ''
            edge_dn = ''

        ret = newline1 + edge_up + ret + edge_dn + newline2

        return ret

    def _format_line(self, text, level, prefix, sep = '\t'):
        tabs = sep*level
        return f"{tabs}{prefix}{text}\n"

    def lisp_repr(self, node = None):
        if node is None: node = self.root
        left  = self.lisp_repr(node.left) if node.left is not None else None
        right = self.lisp_repr(node.right) if node.right is not None else None
        return f"({left}, {node.value}, {right})"

    def to_list(self):
        return [node for node in self]

    def rebalance(self, inplace = False):
        tree = Tree(values = self.rebalance_subtree())
        if inplace:
            self.root = tree.root
        return tree

    def rebalance_subtree(self, values = None):

        values = self.values if values is None else values

        if len(values) < 2:
            return values

        halfway = len(values) // 2
        ls = values[:halfway]
        x = values[halfway]
        rs = values[halfway+1:]

        return [x] + self.rebalance_subtree(ls) + self.rebalance_subtree(rs)

depth = 6
n = sum([2**k for k in range(depth)])
values = [random.randint(-10000, 10000) for k in range(n)]

# worst-case
# values = sorted([random.randint(-100, 100) for k in range(n)])

# double-half worst-case
# values = sorted([random.randint(-100, 100) for k in range(n)])
# values = values[:len(values)//2] + values[len(values)//2:][::-1]

tree = Tree(values)

print(tree)
print('='*42)
print(tree.rebalance())

