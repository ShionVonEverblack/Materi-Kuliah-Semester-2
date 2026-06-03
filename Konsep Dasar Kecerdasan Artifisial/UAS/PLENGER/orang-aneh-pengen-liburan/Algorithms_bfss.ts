interface GraphNode {
  id: string;
  name: string;
}


interface BFSState {
  location:   GraphNode;
  visited:    Set<string>;
  budgetUsed: number;       
  path:       GraphNode[];  
  depth:      number;       
}

const DISTANCES: Record<string, Record<string, number>> = {
  A: { B: 2,  C: 4,  D: 3  },
  B: { A: 2,  C: 2,  D: 10 },
  C: { A: 4,  B: 2,  D: 3  },
  D: { A: 3,  B: 10, C: 3  },
};

function getDistance(from: GraphNode, to: GraphNode): number {
  return DISTANCES[from.id]?.[to.id] ?? Infinity;
}

function passesConstraintsBFS(
  node:  GraphNode,
  state: BFSState
): boolean {

  if (state.visited.has(node.id)) return false;
  return true;
}


interface BFSResult {
  route:           GraphNode[];
  totalCost:       number;
  totalSteps:      number;
  nodesExplored:   number;
  executionTimeMs: number;
}

function bfsSearch(
  startNode:  GraphNode,
  candidates: GraphNode[]
): BFSResult {
  const startTime = performance.now();
  let nodesExplored = 0;

  
  const queue: BFSState[] = [{
    location:   startNode,
    visited:    new Set([startNode.id]),
    budgetUsed: 0,
    path:       [],
    depth:      0,
  }];

  const completedPaths: BFSState[] = [];

  console.log("PERHITUNGAN MANUAL BFS");
  console.log(`\nStart Node: ${startNode.id}`);
  console.log(`Candidates: [${candidates.map(c => c.id).join(", ")}]`);
  console.log(`\nQueue Awal: [ (${startNode.id}, visited={${startNode.id}}, path=[], depth=0, jarak=0) ]`);

  let step = 0;

  while (queue.length > 0) {
    const current = queue.shift()!;
    step++;

    console.log(`LANGKAH ${step} — Ambil ${current.location.id} dari Queue`);
    console.log(`  Depth    : ${current.depth}`);
    console.log(`  Jalur    : ${current.path.length > 0 ? startNode.id + " → " + current.path.map(n => n.id).join(" → ") : startNode.id + " (start)"}`);
    console.log(`  Visited  : {${[...current.visited].join(", ")}}`);
    console.log(`  Jarak    : ${current.budgetUsed}`);

    let hasChild = false;

    for (const node of candidates) {
      nodesExplored++;

      const distKm = getDistance(current.location, node);

      if (!passesConstraintsBFS(node, current)) {
        console.log(`  • ${node.id} → sudah visited? YA → SKIP ✗`);
        continue;
      }

      const newBudget = current.budgetUsed + distKm;

      hasChild = true;

      console.log(`  • ${node.id} → sudah visited? TIDAK → masukkan ✓`);
      console.log(`         jarak ${current.location.id}→${node.id} = ${distKm}, total = ${current.budgetUsed}+${distKm} = ${newBudget}`);

      queue.push({
        location:   node,
        visited:    new Set([...current.visited, node.id]),
        budgetUsed: newBudget,
        path:       [...current.path, node],
        depth:      current.depth + 1,
      });
    }

    if (!hasChild && current.path.length > 0) {
      console.log(`  → Tidak ada child, simpan ke completedPaths`);
      completedPaths.push(current);
    }
    console.log(`\n  Queue sekarang (${queue.length} item):`);
    if (queue.length === 0) {
      console.log(`    (KOSONG)`);
    } else {
      queue.forEach((s, i) => {
        const pathStr = startNode.id + " → " + s.path.map(n => n.id).join(" → ");
        console.log(`    [${i}] (${s.location.id}, d=${s.depth}, jalur: ${pathStr}, jarak=${s.budgetUsed})`);
      });
    }
  }

  const executionTimeMs = performance.now() - startTime;

  completedPaths.sort((a, b) => b.path.length - a.path.length || a.budgetUsed - b.budgetUsed);
  const best = completedPaths[0] ?? null;
  console.log("SEMUA JALUR YANG DITEMUKAN (completedPaths)");

  completedPaths.forEach((s, i) => {
    const pathStr = startNode.id + " → " + s.path.map(n => n.id).join(" → ");
    console.log(`  ${i + 1}. ${pathStr}  |  jarak = ${s.budgetUsed}  |  depth = ${s.depth}`);
  });


  console.log("SORTING (path terpanjang → jarak terkecil)");

  completedPaths.forEach((s, i) => {
    const pathStr = startNode.id + " → " + s.path.map(n => n.id).join(" → ");
    const medal = i === 0 ? "  TERBAIK" : i === 1 ? " " : i === 2 ? " " : "";
    console.log(`  ${i + 1}. ${pathStr}  |  jarak = ${s.budgetUsed}${medal}`);
  });


  console.log("Hasil (BFSResult)");


  const result: BFSResult = {
    route:           best?.path ?? [],
    totalCost:       best?.budgetUsed ?? 0,
    totalSteps:      best?.depth ?? 0,
    nodesExplored,
    executionTimeMs,
  };

  console.log(`  route          : ${startNode.id} → ${result.route.map(n => n.id).join(" → ")}`);
  console.log(`  totalCost      : ${result.totalCost}`);
  console.log(`  totalSteps     : ${result.totalSteps}`);
  console.log(`  nodesExplored  : ${result.nodesExplored}`);
  console.log(`  executionTimeMs: ${result.executionTimeMs.toFixed(2)} ms`);

  return result;
}


const nodeA: GraphNode = { id: "A", name: "Node A" };
const nodeB: GraphNode = { id: "B", name: "Node B" };
const nodeC: GraphNode = { id: "C", name: "Node C" };
const nodeD: GraphNode = { id: "D", name: "Node D" };

console.log("\n");

console.log("\n");

const result = bfsSearch(nodeA, [nodeB, nodeC, nodeD]);

console.log(` Jalur Terbaik : ${nodeA.id} → ${result.route.map(n => n.id).join(" → ")}`);
console.log(` Total Jarak   : ${result.totalCost}`);
console.log(` Total Langkah : ${result.totalSteps}`);
console.log(` Nodes Explored: ${result.nodesExplored}`);

