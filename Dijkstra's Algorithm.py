#Implementation of Dijkstra's Algorithm in Python
import heapq  # for priority queue (min-heap)

def dijkstra(graph, start):
    """
    Dijkstra's Algorithm to find the shortest path from a start node
    to all other nodes in a weighted graph.
    """
    # Step 1️⃣: Initialize all distances as infinity
    distances = {node: float('inf') for node in graph}
    distances[start] = 0  # distance to start node = 0

    # Step 2️⃣: Use a priority queue (min-heap) to always pick smallest distance node
    pq = [(0, start)]  # (distance, node)

    # Step 3️⃣: Process the priority queue
    while pq:
        current_distance, current_node = heapq.heappop(pq)

        # Skip if we already found a shorter path
        if current_distance > distances[current_node]:
            continue

        # Step 4️⃣: Explore all neighbors
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight  # new distance through current node

            # Step 5️⃣: If new path is shorter, update and push to queue
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    return distances
graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'C': 5, 'D': 10},
    'C': {'E': 3},
    'D': {'F': 11},
    'E': {'D': 4, 'F': 5},
    'F': {}
}

start_node = 'A'
result = dijkstra(graph, start_node)

print(f"Shortest distances from {start_node}:")
for node, dist in result.items():
    print(f"{node}: {dist}")
