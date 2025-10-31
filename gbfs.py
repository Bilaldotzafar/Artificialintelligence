import heapq

def gbfs(graph, start, goal, heuristic):
    pq = [(heuristic[start], start)]
    visited = set()
    
    while pq:
        priority, node = heapq.heappop(pq)
        
        if node in visited:
            continue
        
        visited.add(node)
        print(node, end=' ')
        
        if node == goal:
            return True
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                priority = heuristic[neighbor]
                heapq.heappush(pq, (priority, neighbor))
    
    return False