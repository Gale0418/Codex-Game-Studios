#!/usr/bin/env python3
"""Executable toy inventory/position model; --bug deliberately duplicates loot."""
import hashlib
import json
import random
import sys


def main():
    case = json.load(sys.stdin)
    rng = random.Random(case["seed"])
    actions = case.get("actions")
    if actions is None:
        actions = [{"op": "pickup", "id": 0}, {"op": "pickup", "id": 0}]
        for _ in range(28):
            op = rng.choice(["pickup", "move", "extract", "drop"])
            if case["policy"] == "greedy":
                op = rng.choice(["pickup", "pickup", "extract"])
            elif case["policy"] == "cautious":
                op = rng.choice(["pickup", "extract", "extract"])
            elif case["policy"] == "adversarial":
                op = rng.choice(["pickup", "pickup", "move", "drop"])
            actions.append({"op": op, "id": rng.randrange(6), "dx": rng.randint(-3, 3)})
    ground, bag, stash, x = list(range(6)), [], [], 0
    conservation, bounds = True, True
    for action in actions:
        op, item = action["op"], action.get("id")
        if op == "pickup":
            if item in ground:
                ground.remove(item)
                bag.append(item)
            elif "--bug" in sys.argv and item in bag:
                bag.append(item)
        elif op == "drop" and item in bag:
            bag.remove(item)
            ground.append(item)
        elif op == "extract":
            stash.extend(bag)
            bag.clear()
        elif op == "move":
            x = min(5, max(0, x + action["dx"]))
        conservation &= sorted(ground + bag + stash) == list(range(6))
        bounds &= 0 <= x <= 5
    state = json.dumps([sorted(ground), sorted(bag), sorted(stash), x])
    print(json.dumps({"checks": {"conservation": conservation, "bounds": bounds},
                      "actions": actions, "state_digest": hashlib.sha256(state.encode()).hexdigest(),
                      "metrics": {"extracted": len(stash), "position": x}}))


if __name__ == "__main__":
    main()
