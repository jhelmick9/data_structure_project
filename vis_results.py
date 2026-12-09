
import csv
import matplotlib.pyplot as plt
from pathlib import Path

base_path = Path(__file__).resolve().parent

with open(base_path / "results.csv", "r") as f:
    results = list(csv.DictReader(f))

sizes = [int(row["dataset_size"]) for row in results]
searches = [int(row["searches"]) for row in results]

linear_comp = [float(row["linear_comparisons"]) for row in results]
bst_comp = [float(row["bst_comparisons"]) for row in results]
btree_comp = [float(row["btree_comparisons"]) for row in results]

# Average execution time per search in milliseconds
linear_time = [
    float(row["linear_time"]) * 1000 / int(row["searches"])
    for row in results
]

bst_time = [
    float(row["bst_time"]) * 1000 / int(row["searches"])
    for row in results
]

btree_time = [
    float(row["btree_time"]) * 1000 / int(row["searches"])
    for row in results
]

bst_speedup = [float(row["bst_speedup"]) for row in results]
btree_speedup = [float(row["btree_speedup"]) for row in results]

graphs = base_path / "graphs"
graphs.mkdir(exist_ok=True)


# Graph 1 Average Comparisons

plt.figure(figsize=(10, 6))

plt.plot(sizes, linear_comp, marker="o", label="Linear Search")
plt.plot(sizes, bst_comp, marker="o", label="Balanced BST")
plt.plot(sizes, btree_comp, marker="o", label="B-Tree")

plt.xscale("log")
plt.yscale("log")

plt.title("Average Search Comparisons")
plt.xlabel("Dataset Size")
plt.ylabel("Average Key Comparisons")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(graphs / "comparisons.png", dpi=300)
plt.close()


# Graph 2 Execution Time

plt.figure(figsize=(10, 6))

plt.plot(sizes, linear_time, marker="o", label="Linear Search")
plt.plot(sizes, bst_time, marker="o", label="Balanced BST")
plt.plot(sizes, btree_time, marker="o", label="B-Tree")

plt.xscale("log")
plt.yscale("log")

plt.title("Average Execution Time per Search")
plt.xlabel("Dataset Size")
plt.ylabel("Milliseconds per Search")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(graphs / "execution_time.png", dpi=300)
plt.close()


# Graph 3 Speedup

plt.figure(figsize=(10, 6))

x = list(range(len(sizes)))
width = 0.35

plt.bar(
    [i - width / 2 for i in x],
    bst_speedup,
    width,
    label="Balanced BST"
)

plt.bar(
    [i + width / 2 for i in x],
    btree_speedup,
    width,
    label="B-Tree"
)

plt.xticks(x, sizes)
plt.axhline(1, linestyle="--", color="gray", label="Linear Search")

plt.title("Speedup Compared to Linear Search")
plt.xlabel("Dataset Size")
plt.ylabel("Speedup (x)")
plt.legend()
plt.tight_layout()

plt.savefig(graphs / "speedup.png", dpi=300)
plt.close()

