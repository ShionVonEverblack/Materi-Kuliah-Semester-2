# graph & heuristic

graph = {
    'S': {'A': 100, 'B': 3, 'E': 14, 'F': 4},
    'A': {'C': 4},
    'B': {'D': 4},
    'C': {'I': 50},
    'D': {'I': 50},
    'E': {'H': 16},
    'F': {'H': 16},
    'H': {'I': 30},
    'I': {'G': 10},
    'G': {}
}

heuristic = {
    'S': 0, 'A': 60, 'B': 50, 'C': 55,
    'D': 50, 'E': 56, 'F': 50,
    'H': 39, 'I': 0, 'G': 0
}

# algoritma A*

def a_star(start, goal):
    open_list = [start]
    g = {start: 0}
    parent = {start: None}

    while open_list:
        current = min(open_list, key=lambda x: g[x] + heuristic[x])   # pilih node dengan f terkecil

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1]

        open_list.remove(current)

        for neighbor in graph[current]:
            new_cost = g[current] + graph[current][neighbor]

            if neighbor not in g or new_cost < g[neighbor]:
                g[neighbor] = new_cost
                parent[neighbor] = current
                open_list.append(neighbor)

    return None

# jalankan

path = a_star('S', 'G')
print("Jalur terpendek:", ' -> '.join(path))
print("Total biaya:", sum(graph[path[i]][path[i+1]] for i in range(len(path)-1)))
