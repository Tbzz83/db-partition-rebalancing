from fixed_num_partitions import Manager

NUM_PARTITIONS=1_000
NUM_NODES=5
NUM_KEYS=10_000

def main():
    manager = Manager(NUM_PARTITIONS, NUM_KEYS, NUM_NODES)

    keys = [1,2,3,4,5,6,7,8,9,10,1000]
    manager.add_keys(keys)

    print(manager.get_partition_from_key(10))
    print(manager.get_node_from_key(100))

if __name__ == "__main__":
    main()
