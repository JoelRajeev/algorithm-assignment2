import heapq
import sys

class TransportationNetwork:
    def __init__(self):
        self.graph = {}
        self.nodes = set()

    def add_road(self, u, v, weight):
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []
        self.graph[u].append((v, weight))
        self.graph[v].append((u, weight)) # Assuming undirected roads for a general network
        self.nodes.add(u)
        self.nodes.add(v)

    def dijkstra(self, source, destination):
        distances = {node: float('inf') for node in self.nodes}
        distances[source] = 0
        priority_queue = [(0, source)]
        parent = {node: None for node in self.nodes}
        steps = []

        while priority_queue:
            current_distance, current_node = heapq.heappop(priority_queue)

            if current_distance > distances[current_node]:
                continue

            steps.append(f"Visiting node {current_node}, current min distance: {current_distance}")

            if current_node == destination:
                break

            for neighbor, weight in self.graph.get(current_node, []):
                distance = current_distance + weight
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    parent[neighbor] = current_node
                    heapq.heappush(priority_queue, (distance, neighbor))
                    steps.append(f"  Updating neighbor {neighbor}: new distance {distance} via {current_node}")

        path = []
        curr = destination
        while curr is not None:
            path.append(curr)
            curr = parent[curr]
        path.reverse()

        return distances[destination], path, steps

def format_output(network, source, destination, total_time, path, steps):
    output = []
    output.append("=" * 60)
    output.append("SMART TRANSPORTATION SYSTEM - SHORTEST PATH ANALYSIS")
    output.append("=" * 60)
    
    output.append("\nLIST OF INTERSECTIONS (NODES):")
    output.append(", ".join(sorted(network.nodes)))

    output.append("\nLIST OF ROADS (EDGES) WITH TRAVEL TIME/CONGESTION WEIGHT:")
    output.append(f"{'Source':<15} | {'Destination':<15} | {'Weight (Time)':<15}")
    output.append("-" * 50)
    seen_edges = set()
    for u in network.graph:
        for v, w in network.graph[u]:
            edge = tuple(sorted((u, v)))
            if edge not in seen_edges:
                output.append(f"{u:<15} | {v:<15} | {w:<15}")
                seen_edges.add(edge)

    output.append(f"\nSOURCE POINT: {source}")
    output.append(f"DESTINATION POINT: {destination}")

    output.append("\nALGORITHM STEPS (DISTANCE UPDATES):")
    for step in steps:
        output.append(step)

    output.append("\n" + "=" * 30)
    output.append("FINAL RESULTS")
    output.append("=" * 30)
    output.append(f"SHORTEST PATH: {' -> '.join(path)}")
    output.append(f"MINIMUM TOTAL TRAVEL TIME: {total_time} units")
    
    output.append("\nTIME COMPLEXITY:")
    output.append("Dijkstra's Algorithm with Fibonacci Heap: O(E + V log V)")
    output.append("Using Binary Heap (as implemented here): O((E + V) log V)")
    output.append("Where V is the number of intersections and E is the number of roads.")
    
    return "\n".join(output)

def main():
    network = TransportationNetwork()
    
    # Define a sample transportation network
    # Nodes: A, B, C, D, E, F
    network.add_road('Intersection_A', 'Intersection_B', 4)
    network.add_road('Intersection_A', 'Intersection_C', 2)
    network.add_road('Intersection_B', 'Intersection_C', 5)
    network.add_road('Intersection_B', 'Intersection_D', 10)
    network.add_road('Intersection_C', 'Intersection_E', 3)
    network.add_road('Intersection_E', 'Intersection_D', 4)
    network.add_road('Intersection_D', 'Intersection_F', 11)

    source = 'Intersection_A'
    destination = 'Intersection_F'

    if source not in network.nodes or destination not in network.nodes:
        print("Error: Source or Destination not in network.")
        return

    total_time, path, steps = network.dijkstra(source, destination)
    
    final_output = format_output(network, source, destination, total_time, path, steps)
    
    print(final_output)
    
    with open('transport_shortest_path_output.txt', 'w') as f:
        f.write(final_output)
    
    print("\n[SUCCESS] Results saved to transport_shortest_path_output.txt")

if __name__ == "__main__":
    main()
