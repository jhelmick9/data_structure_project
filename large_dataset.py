import json

positions = ["P", "C", "1B", "2B", "3B", "SS", "OF"]

for size in [10000, 50000, 100000]:
    with open(f"players_{size}.jsonl", "w") as file:
        for i in range(1, size + 1):
            player = {
                "id": i,
                "name": f"Player {i}",
                "team": "Muskingum",
                "position": positions[(i - 1) % len(positions)]
            }

            file.write(json.dumps(player) + "\n")

    print(f"Generated {size} players.")