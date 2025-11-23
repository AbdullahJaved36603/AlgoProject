# ==============================================================================
# 6. visualization.py
# ==============================================================================
import matplotlib.pyplot as plt

def plot_step(graph, vehicles, resource_points, step_number=0, save_path=None):
    plt.figure(figsize=(14, 10))
    
    # Plot all nodes
    xs, ys = [], []
    for n, coord in graph.nodes_coord.items():
        xs.append(coord[0])
        ys.append(coord[1])
    plt.scatter(xs, ys, c='lightblue', s=30, alpha=0.6, zorder=1)
    
    # Resource points (supply hubs)
    for r in resource_points.keys():
        if r in graph.nodes_coord:
            x, y = graph.nodes_coord[r]
            plt.scatter(x, y, c='green', s=200, marker='s', zorder=3, edgecolors='darkgreen', linewidth=2)
            plt.text(x, y, 'S', fontsize=10, ha='center', va='center', weight='bold')
    
    # Plot edges
    for (u, v), e in graph.edges.items():
        if u in graph.nodes_coord and v in graph.nodes_coord:
            x0, y0 = graph.nodes_coord[u]
            x1, y1 = graph.nodes_coord[v]
            color = 'red' if not e['active'] else 'gray'
            alpha = 0.3 if not e['active'] else 0.2
            plt.plot([x0, x1], [y0, y1], c=color, alpha=alpha, linewidth=0.5, zorder=0)
    
    # Vehicle colors
    colors = ['orange', 'purple', 'cyan', 'magenta', 'brown', 'pink', 'lime']
    
    # Plot vehicle paths and positions
    for i, v in enumerate(vehicles):
        color = colors[i % len(colors)]
        path_nodes = v['route'][:v['position_index']+1]
        
        if len(path_nodes) > 1:
            xs_path = [graph.nodes_coord[n][0] for n in path_nodes]
            ys_path = [graph.nodes_coord[n][1] for n in path_nodes]
            plt.plot(xs_path, ys_path, c=color, linewidth=2.5, alpha=0.8, 
                    label=f"{v['id']} (Load: {v['current_load']}/{v['capacity']})", zorder=2)
        
        # Current position
        if path_nodes:
            curr_node = path_nodes[-1]
            x, y = graph.nodes_coord[curr_node]
            plt.scatter(x, y, c=color, s=150, marker='o', zorder=4, edgecolors='black', linewidth=2)
            plt.text(x, y+20, v['id'], fontsize=8, ha='center', weight='bold')
        
        # Annotate nodes with step number when visited
        for node, step in v['step_visited'].items():
            if node in graph.nodes_coord:
                x, y = graph.nodes_coord[node]
                plt.text(x, y-20, f"Step {step}", fontsize=6, ha='center', 
                        color=color, weight='bold', alpha=0.8)
    
    plt.title(f'Disaster Relief Routing - Step {step_number}', fontsize=14, weight='bold')
    plt.xlabel('X Coordinate')
    plt.ylabel('Y Coordinate')
    plt.legend(loc='upper right', fontsize=9)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=100, bbox_inches='tight')
        print(f"Saved plot to {save_path}")
    
    plt.show()
