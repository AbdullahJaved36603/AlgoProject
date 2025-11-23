# ==============================================================================
# 7. main.py
# ==============================================================================
def compute_stats(graph, vehicles):
    total_cost = 0
    total_reliability = []
    priority_served = 0
    priority_total = 0
    
    for v in vehicles:
        for u, w in v['edges_used']:
            key = (min(u,w), max(u,w))
            if key in graph.edges:
                edge = graph.edges[key]
                total_cost += edge['cost']
                total_reliability.append(edge['rel'])
        
        for node in v['route'][:v['position_index']+1]:
            if node in graph.node_attrs:
                priority_total += graph.node_attrs[node]['priority']
                priority_served += graph.node_attrs[node]['priority']
    
    avg_reliability = sum(total_reliability)/len(total_reliability) if total_reliability else 0
    priority_score = priority_served/max(1, priority_total)
    return total_cost, avg_reliability, priority_score

def main():
    # Step 1: Generate or read dataset
    dataset_file = generate_random_graph(num_nodes=30, num_edges=80, seed=42)
    with open(dataset_file, 'r') as f:
        data = json.load(f)
    
    # Step 2: Build graph
    graph = Graph()
    for nid, attr in data['nodes'].items():
        graph.add_node(int(nid), tuple(attr['coord']), attr['demand'], 
                      attr['priority'], attr['service_time'])
    for e in data['edges']:
        graph.add_edge(e['u'], e['v'], e['cost'], e['rel'])
    
    resource_points = {int(k): v for k, v in data['resource_points'].items()}
    depot = data.get('depot', 0)
    
    # Step 3: Initialize vehicles
    vehicles = []
    for i in range(3):
        vehicles.append({
            'id': f'Vehicle_{i+1}',
            'capacity': 50,
            'current_load': 50,
            'route': [depot],
            'position_index': 0,
            'edges_used': [],
            'finished': False,
            'step_visited': {depot: 0},  # Track which step each node was visited
            'steps_taken': 1
        })
    
    # Step 4: Greedy allocation
    assignments = greedy_allocation(graph, vehicles, depot)
    
    # Step 5: Plan routes using Dijkstra
    print("\n=== Planning Routes ===")
    for v in vehicles:
        assigned = assignments[v['id']]
        v['route'] = plan_vehicle_route(graph, depot, assigned)
        print(f"{v['id']}: Assigned {len(assigned)} nodes, Route length: {len(v['route'])}")
    
    # Step 6: Initial visualization
    print("\n=== Initial State ===")
    plot_step(graph, vehicles, resource_points, step_number=0)
    tc, ar, ps = compute_stats(graph, vehicles)
    print(f"Stats -> Cost: {tc:.2f}, Reliability: {ar:.3f}, Priority: {ps:.3f}")
    
    # Step 7: Interactive simulation
    step_count = 0
    while True:
        print("\n" + "="*50)
        print("Commands: 1=Advance step | 2=Block road | 0=Quit")
        cmd = input("Enter command: ").strip()
        
        if cmd == '0':
            print("Simulation ended.")
            break
        elif cmd == '1':
            step_count += 1
            for v in vehicles:
                simulate_vehicle_step(graph, v, resource_points)
            
            tc, ar, ps = compute_stats(graph, vehicles)
            print(f"\nStep {step_count} Stats -> Cost: {tc:.2f}, Reliability: {ar:.3f}, Priority: {ps:.3f}")
            
            # Check if all finished
            if all(v['finished'] for v in vehicles):
                print("\n*** All vehicles have completed their routes! ***")
            
            plot_step(graph, vehicles, resource_points, step_number=step_count)
            
        elif cmd == '2':
            try:
                u = int(input("Enter first node of edge to block: "))
                v_node = int(input("Enter second node: "))
                graph.set_edge_active(u, v_node, False)
                print(f"Blocked edge ({u}, {v_node})")
                
                # Replan for vehicles not finished
                for veh in vehicles:
                    if not veh['finished'] and veh['position_index'] < len(veh['route'])-1:
                        start = veh['route'][veh['position_index']]
                        # Find remaining unvisited nodes
                        remaining = veh['route'][veh['position_index']+1:]
                        if remaining:
                            new_route = plan_vehicle_route(graph, start, remaining)
                            if new_route:
                                veh['route'] = veh['route'][:veh['position_index']+1] + new_route[1:]
                                print(f"Replanned route for {veh['id']}")
            except Exception as e:
                print(f"Error: {e}")
        else:
            print("Invalid command")

if __name__ == "__main__":
    main()