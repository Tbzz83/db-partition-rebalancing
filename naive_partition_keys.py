from collections import defaultdict

num_keys = 100

n = 10

nodes = defaultdict(list)

def hash_key(key: int) -> int:
    return key % n

for key in range(num_keys):
    hash = hash_key(key)
    nodes[hash].append(key)

for node, keys in nodes.items():
    print(f"Node: {node}\nKeys: {keys}")
