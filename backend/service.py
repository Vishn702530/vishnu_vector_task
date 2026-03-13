from .schemas import Node, Edge
from collections import defaultdict, deque
from typing import List

def is_dag(nodes: List[Node], edges: List[Edge]) -> bool:
    """
    Checks if the graph formed by nodes and edges is(DAG).
    Uses Kahn's algorithm .
    """
    if not nodes:
        return True 
    if not edges:
        return True  
    node_ids = {node.id for node in nodes}
    adjacency = defaultdict(list)
    in_degree = defaultdict(int)
    for node in nodes:
        in_degree[node.id] = 0
    for edge in edges:
        if edge.source in node_ids and edge.target in node_ids:
            adjacency[edge.source].append(edge.target)
            in_degree[edge.target] += 1
    queue = deque([node_id for node_id in node_ids if in_degree[node_id] == 0])
    visited_count = 0
    while queue:
        current = queue.popleft()
        visited_count += 1
        for neighbor in adjacency[current]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    return visited_count == len(node_ids)
