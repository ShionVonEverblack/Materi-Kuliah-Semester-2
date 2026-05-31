from typing import Dict, List, Optional, Set, Tuple

Graph = Dict[str, List[str]]

def dls(graph: Graph, current: str, goal: str, limit: int, path: List[str], visited: Set[str]) -> Optional[List[str]]:
    """
    Depth-Limited Search (DFS dengan batas kedalaman).
    Mengembalikan path jika goal ditemukan dalam limit, kalau tidak None.
    """
    if current == goal:
        return path

    if limit == 0:
        return None

    # Hindari loop pada path saat ini (cycle prevention)
    visited.add(current)

    for nxt in graph.get(current, []):
        if nxt in visited:
            continue
        res = dls(graph, nxt, goal, limit - 1, path + [nxt], visited)
        if res is not None:
            return res

    visited.remove(current)
    return None


def iterative_deepening_search(graph: Graph, start: str, goal: str, max_depth: int = 50) -> Tuple[Optional[List[str]], int]:
    """
    IDS: jalankan DLS berulang dari limit=0..max_depth.
    Return: (path, depth_found). Jika tidak ketemu: (None, -1)
    """
    for depth in range(max_depth + 1):
        found = dls(graph, start, goal, depth, [start], set())
        if found is not None:
            return found, depth
    return None, -1


# ====== Data graf rute UNESA ======
graph = {
    "UNESA Ketintang": ["W1 Ketintang Exit"],
    "W1 Ketintang Exit": ["W2 Ahmad Yani"],
    "W2 Ahmad Yani": ["W3 Wonokromo", "W5 Mayjen Sungkono"],
    "W3 Wonokromo": ["W4 Diponegoro"],
    "W4 Diponegoro": ["W5 Mayjen Sungkono"],
    "W5 Mayjen Sungkono": ["W6 Satelit"],
    "W6 Satelit": ["W7 Wiyung", "W8 Babatan"],
    "W7 Wiyung": ["W9 Lakarsantri"],
    "W8 Babatan": ["W10 Lidah Kulon"],
    "W9 Lakarsantri": ["W10 Lidah Kulon"],
    "W10 Lidah Kulon": ["UNESA Lidah Wetan (GOAL)"],
    "UNESA Lidah Wetan (GOAL)": []
}

start = "UNESA Ketintang"
goal  = "UNESA Lidah Wetan (GOAL)"

path, depth_found = iterative_deepening_search(graph, start, goal, max_depth=20)

print("Depth ditemukan:", depth_found)
print("Rute:", " -> ".join(path) if path else "Tidak ditemukan")