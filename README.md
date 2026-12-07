This is a simple simulation of partition of DB keys to different nodes.
I got the inspiration to do this from the partition rebalancing section of 
the book 'Designing Data Intensive Applications'.

This project doesn't deal with actual 'values' that may be associated with keys (ie. rows/cols of data etc.).
Rather it sets up the system for a 'Manager' that would end up handling requests for data associated with 
those keys. See 'fixed_num_partitions.py' for an example of a 'Manager' that can - given a desired 'key' - return either the compute 'Node' or the 'Partition' that the key resides on. Internally, this 'Manager' uses a Segment tree to store partitions that have a range of keys associated with them, which preserves the ability to perform range queries (not yet implemented) over keys


# TODO
- Range queries. Given a key range (eg. [1,100], [[30,45], [48,100]]) return all the partitions that correspond to that key range in order.
- Split up project such that fixed_num_partitions has its own folder.
