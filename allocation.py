# ==============================================================================
# 3. allocation.py
# ==============================================================================
def greedy_allocation(graph, vehicles, depot):
    """
    Assign nodes to vehicles in round-robin order based on priority
    """
    assignments = {v['id']: [] for v in vehicles}
    # FIX: Exclude depot from assignments
    nodes_sorted = sorted(
        [(nid, attr) for nid, attr in graph.node_attrs.items() if nid != depot],
        key=lambda x: (-x[1]['priority'], x[1]['demand'])
    )
    vehicle_index = 0
    for node_id, attr in nodes_sorted:
        assignments[vehicles[vehicle_index]['id']].append(node_id)
        vehicle_index = (vehicle_index + 1) % len(vehicles)
    return assignments