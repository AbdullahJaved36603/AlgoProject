# ==============================================================================
# 4. routing.py
# ==============================================================================
import heapq

def dijkstra(graph, start, goal):
    if start == goal:
        return [start], 0
    
    heap = [(0, start, [])]
    visited = set()
    while heap:
        cost, node, path = heapq.heappop(heap)
        if node in visited:
            continue
        path = path + [node]
        if node == goal:
            return path, cost
        visited.add(node)
        for neighbor, c, r in graph.neighbors(node):
            if neighbor not in visited:
                heapq.heappush(heap, (cost+c, neighbor, path))
    return None, float('inf')

def plan_vehicle_route(graph, depot, assigned_nodes):
    """
    FIX: Create actual path from depot through all assigned nodes and back
    """
    if not assigned_nodes:
        return [depot]
    
    full_route = [depot]
    current = depot
    remaining = assigned_nodes.copy()
    
    # Greedy nearest neighbor
    while remaining:
        best_node = None
        best_cost = float('inf')
        best_path = None
        
        for node in remaining:
            path, cost = dijkstra(graph, current, node)
            if path and cost < best_cost:
                best_cost = cost
                best_node = node
                best_path = path
        
        if best_node is None:
            break
        
        # Add path (skip first node as it's already in route)
        full_route.extend(best_path[1:])
        current = best_node
        remaining.remove(best_node)
    
    return full_route