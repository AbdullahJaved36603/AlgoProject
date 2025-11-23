# ==============================================================================
# 2. graph.py
# ==============================================================================
class Graph:
    def __init__(self):
        self.nodes_coord = {}
        self.node_attrs = {}
        self.edges = {}
        self.adj = {}

    def add_node(self, node_id, coord, demand, priority, service_time):
        self.nodes_coord[node_id] = coord
        self.node_attrs[node_id] = {
            'demand': demand,
            'priority': priority,
            'service_time': service_time
        }
        if node_id not in self.adj:
            self.adj[node_id] = []

    def add_edge(self, u, v, cost, rel=1.0):
        # FIX: Store only once per edge pair
        key = (min(u,v), max(u,v))
        if key not in self.edges:
            self.edges[key] = {'cost': cost, 'rel': rel, 'active': True}
        self.adj.setdefault(u, []).append((v, cost, rel))
        self.adj.setdefault(v, []).append((u, cost, rel))

    def neighbors(self, u):
        result = []
        for v, c, r in self.adj.get(u, []):
            key = (min(u,v), max(u,v))
            if self.edges.get(key, {}).get('active', False):
                result.append((v, c, r))
        return result

    def set_edge_active(self, u, v, active=True):
        key = (min(u,v), max(u,v))
        if key in self.edges:
            self.edges[key]['active'] = active