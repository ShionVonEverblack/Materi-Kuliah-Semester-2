def dls(graph, sekarang, tujuan, batas, jalur):
    if sekarang == tujuan:
        return jalur
    if batas == 0:
        return None  # mentok batas

    for tetangga in graph.get(sekarang, []):
        if tetangga in jalur:          # cegah muter/cycle
            continue
        ketemu = dls(graph, tetangga, tujuan, batas - 1, jalur + [tetangga])
        if ketemu is not None:
            return ketemu

    return None  # buntu


def ids(graph, start, goal, max_depth=20):
    """
    IDS = ulangi DLS dari batas 0,1,2,3,... sampai ketemu.
    """
    for batas in range(max_depth + 1):
        hasil = dls(graph, start, goal, batas, [start])
        if hasil is not None:
            return hasil
    return None


def buat_graph_tanpa_arah(nodes, edges):
    g = {n: [] for n in nodes}
    for a, b in edges:
        g[a].append(b)
        g[b].append(a)
    # rapihin urutan biar hasil stabil
    return {k: sorted(v) for k, v in g.items()}


if __name__ == "__main__":
    START = "UNESA Ketintang"
    GOAL  = "UNESA Lidah Wetan"

    # versi ringkas (sesuai file kamu)
    NODES = [
        "UNESA Ketintang",
        "karah",
        "kali rolak",
        "wiyung",
        "lidah",
        "UNESA Lidah Wetan",
    ]
    EDGES = [
        ("UNESA Ketintang", "karah"),
        ("karah", "kali rolak"),
        ("kali rolak", "wiyung"),
        ("wiyung", "lidah"),
        ("lidah", "UNESA Lidah Wetan"),
    ]

    GRAPH = buat_graph_tanpa_arah(NODES, EDGES)

    rute = ids(GRAPH, START, GOAL, max_depth=20)

    print("START:", START)
    print("GOAL :", GOAL)
    print("RUTE :", rute)
    if rute:
        print("Jumlah langkah:", len(rute) - 1)
    else:
        print("Tidak ketemu rute (coba naikkan max_depth)")
