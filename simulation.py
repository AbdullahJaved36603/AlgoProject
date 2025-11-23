# ==============================================================================
# 5. simulation.py
# ==============================================================================
def simulate_vehicle_step(graph, vehicle, resource_points):
    """
    Move vehicle one step along its route, handle delivery and refills
    """
    if vehicle['finished']:
        return
    
    if vehicle['position_index'] < len(vehicle['route'])-1:
        curr = vehicle['route'][vehicle['position_index']]
        nxt = vehicle['route'][vehicle['position_index']+1]
        
        # Add edge used
        vehicle['edges_used'].append((curr, nxt))
        vehicle['position_index'] += 1
        vehicle['step_visited'][nxt] = vehicle['steps_taken']  # Track when visited
        vehicle['steps_taken'] += 1
        
        # Deliver demand
        demand = graph.node_attrs.get(nxt, {}).get('demand', 0)
        if vehicle['current_load'] >= demand:
            vehicle['current_load'] -= demand
        else:
            vehicle['current_load'] = 0
        
        # Refill if resource point
        if nxt in resource_points:
            refill = resource_points[nxt]['refill_amount']
            vehicle['current_load'] = min(vehicle['capacity'], vehicle['current_load'] + refill)
    else:
        vehicle['finished'] = True
