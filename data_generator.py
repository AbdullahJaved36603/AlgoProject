import random
import math
import json
import os

def generate_random_graph(num_nodes=50, num_edges=200, resource_fraction=0.05,
                          demand_range=(1,10), reliability_range=(0.7,1.0), seed=42,
                          filename='data/dataset.json'):
    random.seed(seed)
    os.makedirs('data', exist_ok=True)
    
    nodes = {}
    for i in range(num_nodes):
        x = random.uniform(0,1000)
        y = random.uniform(0,1000)
        demand = random.randint(*demand_range)
        priority = random.randint(1,5)
        service_time = random.uniform(1,5)
        nodes[i] = {'coord': (x,y), 'demand': demand, 'priority': priority, 'service_time': service_time}

    # generate edges - avoid duplicates
    edges = []
    edge_set = set()
    while len(edges) < num_edges:
        u, v = random.sample(range(num_nodes), 2)
        if (min(u,v), max(u,v)) in edge_set:
            continue
        edge_set.add((min(u,v), max(u,v)))
        cost = math.hypot(nodes[u]['coord'][0]-nodes[v]['coord'][0],
                          nodes[u]['coord'][1]-nodes[v]['coord'][1])*random.uniform(0.8,1.5)
        reliability = random.uniform(*reliability_range)
        edges.append({'u': u, 'v': v, 'cost': cost, 'rel': reliability})

    # resource points
    num_resources = max(1, int(num_nodes*resource_fraction))
    resource_nodes = random.sample(list(nodes.keys()), num_resources)
    resource_points = {n: {"refill_amount": 50} for n in resource_nodes}

    # Save to JSON
    dataset = {
        "nodes": nodes,
        "edges": edges,
        "resource_points": resource_points,
        "depot": 0  # FIX: Add depot node
    }
    with open(filename, 'w') as f:
        json.dump(dataset, f, indent=2)
    print(f"Dataset saved to {filename}")
    return filename

if __name__ == "__main__":
    generate_random_graph()

