#!/usr/bin/python3

import itertools
import random
import colors

# build the grid
_color_map = dict(enumerate([colors.red, colors.blue, colors.white]))

def get_random_color(num_colors):
    idx = random.randint(0, num_colors-1)
    return _color_map[idx]

num_rows = 100
num_cols = 100
num_colors = 3
rows = range(num_rows)
cols = range(num_cols)

grid = {}
for i, j in itertools.product(rows, cols):
    grid[i,j] = get_random_color(num_colors)


def print_grid(grid, char='■'):
    for row in rows:
        for col in cols:
            color = grid[(row, col)]
            print(f"{color}{char} {colors.end}", end='')
        print()

def print_subgrid(grid, locations, char='■'):
    for row in rows:
        for col in cols:
            if (row, col) in locations:
                color = grid[(row, col)]
                print(f"{color}{char} {colors.end}", end='')
            else:
                print(f"{colors.black}{char} {colors.end}", end='')
        print()

print_grid(grid)

# find largest contiguous region that's all the same color

class Clusters:

    def __init__(self):
        # item: a tuple (i,j)
        # cluster_idx: an integer >= 0
        # cluster: a list if items
        self.cluster_idx_to_cluster = {}
        self.item_to_cluster_idx = {}
        self._max_cluster_id_used = 0
        # cluster_to_cluster_idx not supported since clusters
        # themselves may not be hashable.

    @property
    def ci2c(self):
        return self.cluster_idx_to_cluster

    @property
    def i(self):
        return set(self.item_to_cluster_idx.keys())

    @property
    def i2c(self):
        return {item : self.get_cluster(item) for item in self.i}

    @property
    def i2ci(self):
        return {item : self.item_to_cluster_idx[item] for item in self.i}

    def get_cluster(self, item):
        idx = self.item_to_cluster_idx[item]
        cluster = self.cluster_idx_to_cluster[idx]
        return cluster

    def get_new_cluster_idx(self):
        self._max_cluster_id_used += 1
        return self._max_cluster_id_used

    def annex(self, item, cluster_idx):

        if item in self.item_to_cluster_idx:
            if self.item_to_cluster_idx[item] == cluster_idx:
                return
            else:
                # this is the tricky part! need to rewrite cluster indices.
                old_idx = self.item_to_cluster_idx[item]
                new_idx = cluster_idx
                for annexed_item in self.ci2c[new_idx].copy():
                    self.cluster_idx_to_cluster[old_idx].add(annexed_item)
                    self.cluster_idx_to_cluster[new_idx].remove(annexed_item)
                    self.item_to_cluster_idx[annexed_item] = old_idx
                del self.cluster_idx_to_cluster[new_idx]
                return

        self.item_to_cluster_idx[item] = cluster_idx

        if cluster_idx in self.cluster_idx_to_cluster:
            self.cluster_idx_to_cluster[cluster_idx].add(item)
        else:
            raise KeyError(f"Cluster idx {cluster_idx} does not exist.")

    def insert(self, item):
        if item in self.item_to_cluster_idx:
            assert item in self.get_cluster(item)
            cluster_idx = self.item_to_cluster_idx[item]
            assert cluster_idx in self.cluster_idx_to_cluster
            return
        cluster_idx = self.get_new_cluster_idx()
        assert cluster_idx not in self.cluster_idx_to_cluster
        self.cluster_idx_to_cluster[cluster_idx] = set([item])
        self.item_to_cluster_idx[item] = cluster_idx


M = Clusters()

ALLOW_DIAGONAL = True

if ALLOW_DIAGONAL:

    neighbor_deltas = (
        (0, +1), (+1, 0), (0, -1), (-1, 0),
        (+1,+1), (-1,+1), (+1,-1), (-1,-1),
    )

else:

    neighbor_deltas = (
        (0, +1), (+1, 0), (0, -1), (-1, 0),
    )


for n, self in enumerate(grid):

    M.insert(self)

    y, x = self
    #print(self)
    for dy, dx in neighbor_deltas:

        neighbor = (y + dy, x + dx)
        if neighbor[0] < 0 or neighbor[0] >= num_rows: continue
        if neighbor[1] < 0 or neighbor[1] >= num_cols: continue

        cluster_idx = M.i2ci[self]

        # TODO: make it clear the grid[self] is a *color*, not a location.
        if grid[neighbor] == grid[self]:
            M.annex(neighbor, cluster_idx)

    #if n == 4: break

sizes = sorted(M.ci2c.items(), key=lambda pair: len(pair[1]), reverse=True)
winner_idx, winner = sizes[0]
print_subgrid(grid, winner)
#print_subgrid(grid, sizes[1][1])
#print_subgrid(grid, sizes[2][1])

print(f"Largest cluster is {winner_idx} with length {len(winner)}")
print(winner)
