
import json
import time
import csv
import random

from pathlib import Path
from statistics import median
from Bst import BinarySearchTree
from b_tree import BTree


def linear_search(players, target_id):
    comparisons = 0

    for player in players:
        comparisons += 1

        if player["id"] == target_id:
            return player, comparisons

    return None, comparisons

    #builds a balanced binary search tree from a sorted list of players.
def build_balanced_tree(tree, players):
    if not players:
        return

    middle = len(players) // 2

    tree.insert(players[middle])

    build_balanced_tree(tree, players[:middle])
    build_balanced_tree(tree, players[middle + 1:])


def benchmark(search_function, target_ids):
    times = []

    for _ in range(3):
        start = time.perf_counter()

        results = [
            search_function(target_id)
            for target_id in target_ids
        ]

        elapsed = time.perf_counter() - start
        times.append(elapsed)

    avg_comparisons = sum(
        comparisons for player, comparisons in results
    ) / len(target_ids)

    return avg_comparisons, median(times), results


def run_experiment(players):
    size = len(players)

    expected = {
        player["id"]: player for player in players
    }

    if len(expected) != size:
        raise ValueError("Duplicate player IDs detected.")

    bst = BinarySearchTree()
    btree = BTree(t=3)

    sorted_players = sorted(
        players, key=lambda player: player["id"]
    )

    build_balanced_tree(bst, sorted_players)

    for player in players:
        btree.insert(player)

    # Select the same search targets for every algorithm.
    rng = random.Random(42)

    target_ids = rng.sample(
        list(expected),
        min(size, 1000)
    )

    linear_avg, linear_time, linear_results = benchmark(
        lambda target: linear_search(players, target),
        target_ids
    )

    bst_avg, bst_time, bst_results = benchmark(
        bst.search,
        target_ids
    )

    btree_avg, btree_time, btree_results = benchmark(
        btree.search,
        target_ids
    )

    # Verify every benchmarked search result.
    for i, target_id in enumerate(target_ids):
        assert linear_results[i][0] == expected[target_id]
        assert bst_results[i][0] == expected[target_id]
        assert btree_results[i][0] == expected[target_id]

    # Verify unsuccessful searches.
    missing_id = max(expected) + 1

    assert linear_search(players, missing_id)[0] is None
    assert bst.search(missing_id)[0] is None
    assert btree.search(missing_id)[0] is None

    bst_speedup = linear_time / bst_time
    btree_speedup = linear_time / btree_time

    print(f"\nDataset Size: {size}")
    print(f"Searches: {len(target_ids)}")

    print(f"Linear Avg Comparisons: {linear_avg:.2f}")
    print(f"BST Avg Comparisons: {bst_avg:.2f}")
    print(f"B-Tree Avg Comparisons: {btree_avg:.2f}")

    print(f"\nLinear Time: {linear_time:.6f} seconds")
    print(f"BST Time: {bst_time:.6f} seconds")
    print(f"B-Tree Time: {btree_time:.6f} seconds")

    print(f"\nBST Speedup: {bst_speedup:.2f}x")
    print(f"B-Tree Speedup: {btree_speedup:.2f}x")


    return {
        "dataset_size": size,
        "searches": len(target_ids),
        "linear_comparisons": linear_avg,
        "bst_comparisons": bst_avg,
        "btree_comparisons": btree_avg,
        "linear_time": linear_time,
        "bst_time": bst_time,
        "btree_time": btree_time,
        "bst_speedup": bst_speedup,
        "btree_speedup": btree_speedup
    }


base_path = Path(__file__).resolve().parent
datasets = []

for file in base_path.glob("players_*.jsonl"):
    with open(file, "r") as f:
        players = [
            json.loads(line)
            for line in f
            if line.strip()
        ]

    if players:
        datasets.append(players)

if not datasets:
    raise FileNotFoundError("No player datasets found.")

# If only one dataset exists, test smaller subsets too.
if len(datasets) == 1:
    full_dataset = datasets[0]

    for size in [100, 500]:
        if size < len(full_dataset):
            datasets.append(full_dataset[:size])

datasets.sort(key=len)

results = []

for players in datasets:
    results.append(run_experiment(players))

with open(base_path / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=results[0].keys()
    )

    writer.writeheader()
    writer.writerows(results)

