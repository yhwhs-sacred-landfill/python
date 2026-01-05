#!/usr/bin/python3

import networkx as nx

nodes = [
    'as',
    'hl',
    'ds',
    'sa',
    'bm',
    'lk',
    'mh',
    'nn',
    'yt',
    'ep',
    'mm',
    'ic',
    'dp',
    'gk',
    'sw',
    'rh',
]

edges = {
    ('ds', 'as'): ['a3s', 'so', 'no5'],
    ('ds', 'hl'): ['a3s', 'so', 'gc', 'no5'],
    ('ds', 'bm'): ['a3s', '3s', 'so', 'gc', 'no5'],
    ('ds', 'sa'): ['so', 'gc', 'no5'],
    ('ds', 'nn'): ['a3s', '3s', 'so', 'gc'],
    ('ds', 'mm'): ['a3s', 'so', 'gc'],
    ('ds', 'yt'): ['a3s', '3s', 'so'],
    ('ds', 'ep'): ['a3s', 'so'],
    ('ds', 'dp'): ['a3s', 'so', 'gc'],
    ('ds', 'gk'): ['a3s', '3s', 'so', 'gc'],
    ('ds', 'sw'): ['a3s', '3s', 'so'],
    ('ds', 'rh'): ['a3s', 'so'],
    ('as', 'dp'): [],
    ('sa', 'mm'): [],
    ('ic', 'mm'): ['a3s', 'so', 'gc'],
    ('as', 'sa'): ['so', 'no5'],
    ('as', 'hl'): ['a3s', 'so', 'no5'],
    ('as', 'bm'): ['no5'],
    ('bm', 'sa'): ['so', 'no5'],
    ('bm', 'hl'): ['no5'],
    ('sa', 'hl'): ['no5'],
    ('bm', 'lk'): ['a3s', '3s', 'gc'],
    ('bm', 'mh'): ['so'],
    ('sa', 'mh'): ['so', 'gc'],
}

edges_y_3s = {k:v for k,v in edges.items() if '3s' in v}
edges_n_3s = {k:v for k,v in edges.items() if '3s' not in v}

edges_y_a3s = {k:v for k,v in edges.items() if 'a3s' in v}
edges_n_a3s = {k:v for k,v in edges.items() if 'a3s' not in v}

edges_y_gc = {k:v for k,v in edges.items() if 'gc' in v}
edges_n_gc = {k:v for k,v in edges.items() if 'gc' not in v}

edges_y_no5 = {k:v for k,v in edges.items() if 'no5' in v}
edges_n_no5 = {k:v for k,v in edges.items() if 'no5' not in v}

edges_y_so = {k:v for k,v in edges.items() if 'so' in v}
edges_n_so = {k:v for k,v in edges.items() if 'so' not in v}

G_3s = nx.Graph() # or DiGraph, MultiGraph, MultiDiGraph, etc.
G_3s.name = '3s'
G_3s.add_nodes_from(nodes)
G_3s.add_edges_from(edges_y_3s, color = 'r')
G_3s.add_edges_from(edges_n_3s, color = 'b')

G_a3s = nx.Graph() # or DiGraph, MultiGraph, MultiDiGraph, etc.
G_a3s.name = 'a3s'
G_a3s.add_nodes_from(nodes)
G_a3s.add_edges_from(edges_y_a3s, color = 'r')
G_a3s.add_edges_from(edges_n_a3s, color = 'b')

G_gc = nx.Graph()
G_gc.name = 'gc'
G_gc.add_nodes_from(nodes)
G_gc.add_edges_from(edges_y_gc, color = 'r')
G_gc.add_edges_from(edges_n_gc, color = 'b')

G_no5 = nx.Graph()
G_no5.name = 'no5'
G_no5.add_nodes_from(nodes)
G_no5.add_edges_from(edges_y_no5, color = 'r')
G_no5.add_edges_from(edges_n_no5, color = 'b')

G_so = nx.Graph()
G_so.name = 'so'
G_so.add_nodes_from(nodes)
G_so.add_edges_from(edges_y_so, color = 'r')
G_so.add_edges_from(edges_n_so, color = 'b')

fig = plt.figure(figsize = (10, 8), dpi = 80)

G = G_so

nx.draw_spring(
    G,
    with_labels=True,
    width=2,
    node_size = 2000,
    node_color = '#222266',
    edge_color = [G.edges[e]['color'] for e in G.edges],
    font_color = '#cccccc',
    font_size = 14,
)

plt.show()
