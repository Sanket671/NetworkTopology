from flask import Flask, render_template, request, jsonify, send_file
import matplotlib
# Set the backend to Agg before importing pyplot
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import networkx as nx
import io
import base64
import numpy as np
import time
import random
from math import comb

app = Flask(__name__)

def calculate_performance_metrics(topology_type, num_devices):
    """Calculate performance metrics for different topologies"""
    metrics = {}
    
    if topology_type == 'star':
        metrics = {
            'latency': 'Low',
            'reliability': 'Medium (Hub SPOF)',
            'scalability': 'Easy',
            'cost': 'Low',
            'cables_required': num_devices,
            'connections': num_devices,
            'efficiency': 'High for small networks'
        }
    elif topology_type == 'mesh':
        connections = comb(num_devices, 2)
        metrics = {
            'latency': 'Very Low',
            'reliability': 'Very High',
            'scalability': 'Difficult',
            'cost': 'Very High',
            'cables_required': connections,
            'connections': connections,
            'efficiency': 'High but expensive'
        }
    elif topology_type == 'bus':
        metrics = {
            'latency': 'Medium',
            'reliability': 'Low (Bus SPOF)',
            'scalability': 'Moderate',
            'cost': 'Very Low',
            'cables_required': num_devices + 1,
            'connections': num_devices,
            'efficiency': 'Low for large networks'
        }
    
    return metrics

def calculate_network_cost(topology_type, num_devices):
    """Calculate approximate network implementation cost"""
    base_device_cost = 50  # $ per device
    cable_cost_per_meter = 2  # $ per meter
    hub_cost = 100  # $ for hub/switch
    installation_cost_per_device = 25  # $ per device
    
    if topology_type == 'star':
        total_cable_meters = num_devices * 10  # Average 10m per device
        total_cost = (num_devices * base_device_cost) + (total_cable_meters * cable_cost_per_meter) + hub_cost + (num_devices * installation_cost_per_device)
    elif topology_type == 'mesh':
        total_connections = comb(num_devices, 2)
        total_cable_meters = total_connections * 15  # Average 15m per connection
        total_cost = (num_devices * base_device_cost) + (total_cable_meters * cable_cost_per_meter) + (num_devices * installation_cost_per_device * 2)  # More complex installation
    elif topology_type == 'bus':
        bus_length = num_devices * 8  # 8m between devices
        total_cable_meters = bus_length + (num_devices * 2)  # Drop cables
        total_cost = (num_devices * base_device_cost) + (total_cable_meters * cable_cost_per_meter) + (num_devices * installation_cost_per_device)
    
    return {
        'total_cost': round(total_cost),
        'device_cost': num_devices * base_device_cost,
        'cabling_cost': total_cable_meters * cable_cost_per_meter,
        'installation_cost': num_devices * installation_cost_per_device,
        'total_cable_meters': total_cable_meters
    }

def simulate_network_failure(G, topology_type, failed_component):
    """Simulate network failure and return affected components"""
    affected_devices = []
    
    if topology_type == 'star':
        if failed_component == 'hub':
            # Hub failure affects all devices
            affected_devices = list(range(1, len([n for n in G.nodes() if isinstance(n, int) and n >= 1]) + 1))
        else:
            # Device failure only affects that device
            device_num = int(failed_component)
            affected_devices = [device_num]
    
    elif topology_type == 'mesh':
        if failed_component.startswith('device_'):
            device_num = int(failed_component.split('_')[1])
            affected_devices = [device_num]  # Only that device is affected in mesh
    
    elif topology_type == 'bus':
        if failed_component == 'bus':
            # Bus failure affects all devices
            affected_devices = list(range(1, len([n for n in G.nodes() if isinstance(n, int)]) + 1))
        else:
            # Device failure only affects that device
            device_num = int(failed_component)
            affected_devices = [device_num]
    
    return affected_devices

# Add this new route to your existing app.py
@app.route('/analyze_network', methods=['POST'])
def analyze_network():
    try:
        data = request.get_json()
        num_devices = int(data['devices'])
        topology_type = data['topology']
        
        # Calculate performance metrics
        performance = calculate_performance_metrics(topology_type, num_devices)
        
        # Calculate cost analysis
        cost_analysis = calculate_network_cost(topology_type, num_devices)
        
        # Generate failure scenarios
        failure_scenarios = []
        if topology_type == 'star':
            failure_scenarios = [
                {'component': 'hub', 'description': 'Central hub failure - ALL devices disconnected'},
                {'component': 'device_1', 'description': 'Single device failure - Only that device affected'}
            ]
        elif topology_type == 'mesh':
            failure_scenarios = [
                {'component': 'device_1', 'description': 'Single device failure - Network remains fully functional'},
                {'component': 'multiple', 'description': 'Multiple device failures - Network adapts automatically'}
            ]
        elif topology_type == 'bus':
            failure_scenarios = [
                {'component': 'bus', 'description': 'Bus cable failure - ALL devices disconnected'},
                {'component': 'device_1', 'description': 'Single device failure - Only that device affected'}
            ]
        
        return jsonify({
            'success': True,
            'performance': performance,
            'cost_analysis': cost_analysis,
            'failure_scenarios': failure_scenarios,
            'recommendation': get_topology_recommendation(topology_type, num_devices)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)})

def get_topology_recommendation(topology_type, num_devices):
    """Provide intelligent recommendations"""
    if topology_type == 'star':
        if num_devices <= 10:
            return "✓ Excellent choice for small networks. Easy to manage and troubleshoot."
        else:
            return "⚠ Consider mesh for better performance in larger networks."
    
    elif topology_type == 'mesh':
        if num_devices <= 5:
            return "✓ Reliable but may be overkill. Consider star topology for cost savings."
        else:
            return "✓ Ideal for critical applications requiring high reliability."
    
    elif topology_type == 'bus':
        if num_devices <= 8:
            return "✓ Cost-effective for small networks. Simple to implement."
        else:
            return "⚠ Not recommended for large networks due to performance limitations."
        

def create_star_topology(num_devices):
    """Create a star topology"""
    G = nx.Graph()
    
    # Add central hub (switch/router)
    G.add_node(0, label='Hub')
    
    # Add devices connected to hub
    for i in range(1, num_devices + 1):
        G.add_node(i, label=f'Device {i}')
        G.add_edge(0, i)
    
    return G

def create_mesh_topology(num_devices):
    """Create a mesh topology"""
    G = nx.Graph()
    
    # Add all devices
    for i in range(1, num_devices + 1):
        G.add_node(i, label=f'Device {i}')
    
    # Connect every device to every other device
    for i in range(1, num_devices + 1):
        for j in range(i + 1, num_devices + 1):
            G.add_edge(i, j)
    
    return G

def create_bus_topology(num_devices):
    """Create a valid bus topology"""
    G = nx.Graph()
    
    # Create a single continuous bus line with (num_devices + 1) bus points
    # So devices can attach to this shared line
    bus_nodes = num_devices + 1
    for i in range(bus_nodes):
        G.add_node(f'bus_{i}', label='Bus')
    
    # Connect bus nodes in a straight line
    for i in range(bus_nodes - 1):
        G.add_edge(f'bus_{i}', f'bus_{i + 1}')
    
    # Add devices and connect each to one bus point
    for i in range(1, num_devices + 1):
        G.add_node(i, label=f'Device {i}')
        G.add_edge(f'bus_{i - 1}', i)  # Connect each device to its corresponding bus point
    
    return G

def draw_topology(G, topology_type):
    """Draw the topology and return base64 image"""
    # Create figure with specific settings to avoid threading issues
    plt.figure(figsize=(12, 8))
    
    try:
        if topology_type == 'star':
            pos = {}
            # Position hub in center
            pos[0] = np.array([0, 0])
            # Position devices in circle around hub
            for i in range(1, len([n for n in G.nodes() if isinstance(n, int) and n >= 1]) + 1):
                angle = 2 * np.pi * (i-1) / (len([n for n in G.nodes() if isinstance(n, int) and n >= 1]))
                pos[i] = np.array([3 * np.cos(angle), 3 * np.sin(angle)])
        
        elif topology_type == 'mesh':
            # Get only device nodes (excluding bus nodes)
            device_nodes = [n for n in G.nodes() if isinstance(n, int)]
            if device_nodes:
                subgraph = G.subgraph(device_nodes)
                pos = nx.circular_layout(subgraph)
            else:
                pos = nx.circular_layout(G)
        
        elif topology_type == 'bus':
            pos = {}
            bus_nodes = [n for n in G.nodes() if isinstance(n, str) and n.startswith('bus_')]
            device_nodes = [n for n in G.nodes() if isinstance(n, int)]
            
            # Position bus nodes in a horizontal line
            bus_nodes_sorted = sorted(bus_nodes, key=lambda x: int(x.split('_')[1]))
            for i, bus_node in enumerate(bus_nodes_sorted):
                pos[bus_node] = np.array([i * 2 - len(bus_nodes_sorted) + 1, 1])
            
            # Position device nodes below the bus
            for i, device_node in enumerate(device_nodes):
                # Distribute devices evenly below the bus
                x_pos = (i / max(1, len(device_nodes) - 1)) * (len(bus_nodes_sorted) * 2 - 2) - (len(bus_nodes_sorted) - 1)
                pos[device_node] = np.array([x_pos, -1])
        
        # Draw nodes with different colors and styles
        node_colors = []
        node_sizes = []
        node_labels = {}
        
        for node in G.nodes():
            if isinstance(node, str) and node.startswith('bus_'):
                # Bus nodes - larger and different color
                node_colors.append('#FF6B6B')
                node_sizes.append(1200)
                node_labels[node] = 'Bus'
            elif node == 0 and topology_type == 'star':
                # Hub node
                node_colors.append('#FF6B6B')
                node_sizes.append(1500)
                node_labels[node] = 'Hub'
            else:
                # Device nodes
                node_colors.append('#4ECDC4')
                node_sizes.append(800)
                if isinstance(node, int):
                    node_labels[node] = f'D{node}'
        
        # Draw edges with different styles
        edge_styles = []
        edge_colors = []
        edge_widths = []
        
        for edge in G.edges():
            # Check if this is a bus segment (both ends are bus nodes)
            if (isinstance(edge[0], str) and edge[0].startswith('bus_') and 
                isinstance(edge[1], str) and edge[1].startswith('bus_')):
                edge_styles.append('solid')
                edge_colors.append('#333333')
                edge_widths.append(3)
            else:
                edge_styles.append('solid')
                edge_colors.append('#666666')
                edge_widths.append(2)
        
        # Draw the graph
        nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=node_sizes, alpha=0.9)
        
        # Draw edges with different styles
        for i, (u, v) in enumerate(G.edges()):
            nx.draw_networkx_edges(G, pos, edgelist=[(u, v)], width=edge_widths[i], 
                                 alpha=0.8, edge_color=edge_colors[i], style=edge_styles[i])
        
        nx.draw_networkx_labels(G, pos, node_labels, font_size=10, font_weight='bold')
        
        # Set title based on topology type
        if topology_type == 'bus':
            device_count = len([n for n in G.nodes() if isinstance(n, int)])
            plt.title(f'Bus Topology - {device_count} Devices', 
                     fontsize=16, fontweight='bold', pad=20)
        elif topology_type == 'star':
            plt.title(f'Star Topology - {len([n for n in G.nodes() if isinstance(n, int) and n >= 1])} Devices', 
                     fontsize=16, fontweight='bold', pad=20)
        else:  # mesh
            plt.title(f'Mesh Topology - {len([n for n in G.nodes() if isinstance(n, int)])} Devices', 
                     fontsize=16, fontweight='bold', pad=20)
        
        plt.axis('off')
        plt.tight_layout()
        
        # Convert plot to base64 string
        img = io.BytesIO()
        plt.savefig(img, format='png', dpi=100, bbox_inches='tight', 
                   facecolor='#f8f9fa', edgecolor='none')
        img_data = base64.b64encode(img.getvalue()).decode()
        img.close()
        
        return img_data
        
    finally:
        # Always close the plot to free memory
        plt.close('all')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate_topology', methods=['POST'])
def generate_topology():
    try:
        data = request.get_json()
        num_devices = int(data['devices'])
        topology_type = data['topology']
        
        if num_devices < 1 or num_devices > 20:
            return jsonify({'error': 'Number of devices must be between 1 and 20'})
        
        # Validate topology type
        if topology_type not in ['star', 'mesh', 'bus']:
            return jsonify({'error': 'Invalid topology type'})
        
        # Create topology
        if topology_type == 'star':
            G = create_star_topology(num_devices)
        elif topology_type == 'mesh':
            G = create_mesh_topology(num_devices)
        elif topology_type == 'bus':
            G = create_bus_topology(num_devices)
        
        # Generate image
        img_data = draw_topology(G, topology_type)
        
        return jsonify({
            'success': True,
            'image': f"data:image/png;base64,{img_data}",
            'devices': num_devices,
            'topology': topology_type
        })
    
    except ValueError:
        return jsonify({'error': 'Please enter a valid number'})
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'})

@app.route('/export_image', methods=['POST'])
def export_image():
    try:
        data = request.get_json()
        if not data or 'image' not in data:
            return jsonify({'error': 'No image data provided'})
            
        img_data = data['image'].split(',')[1]  # Remove data:image/png;base64 prefix
        img_bytes = base64.b64decode(img_data)
        
        return send_file(
            io.BytesIO(img_bytes),
            mimetype='image/png',
            as_attachment=True,
            download_name='network_topology.png'
        )
    
    except Exception as e:
        return jsonify({'error': f'Export failed: {str(e)}'})

if __name__ == '__main__':
    app.run(debug=True, threaded=True)