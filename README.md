This is a simple simulation of partition of DB keys to different nodes.
I got the inspiration to do this from the partition rebalancing section of 
the book 'Designing Data Intensive Applications'.

This project doesn't deal with actual 'values' that may be associated with keys (ie. rows/cols of data etc.).
Rather it sets up the system for a 'Manager' that would end up handling requests for data associated with 
those keys. See 'fixed_num_partitions/manager.py' for an example of a 'Manager' that can - given a desired 'key' - return either the compute 'Node' or the 'Partition' that the key resides on. Internally, this 'Manager' uses a Segment tree to store partitions that have a range of keys associated with them, which preserves the ability to perform range queries (not yet implemented) over keys

I wrote all of the core code logic by hand for this project. Any AI usage is disclosed in AI_DISCLAIMER.md as a log of any work that any code agents perform, for full transparency.

# Layout
- `fixed_num_partitions/`: a fixed number of partitions spread across nodes, managed by a `Manager`.
  - `manager.py` (`Manager`), `partitions.py` (`Partitions`), `partition.py` (`Partition`), `node.py` (`Node`), `log.py` (logger), `demo.py`.
- `naive_partition_keys/`: naive `hash(key) mod N` assignment of keys to nodes.
- `utils/`: project-agnostic helpers.
  - `segment_tree.py` (`SegmentTree`, `TreeNode`).

# Running
From the repo root:
```
python -m fixed_num_partitions.demo
python -m naive_partition_keys.naive_partition_keys
python -m utils.segment_tree
```

# TODO
- Range queries. Given a key range (eg. [1,100], [[30,45], [48,100]]) return all the partitions that correspond to that key range in order.
    - Since this is technically a partitioning project, we don't really ever run queries or fetch data. The idea is that this layer would 
      happen at the beginning of a query, so that the query engine knows exactly which nodes/partitions it needs to query to get the data
      enclosed within the logic of the query. This is almost definitely not the optimal way to do it, as we essentially create additional
      overhead of fetching nodes/partitions before running the actual query, but it's fine for this simple project.
