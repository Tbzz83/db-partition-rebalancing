# AI Disclaimer

- 2026-12-08 (Claude Code, Opus 5.5): Restructured the repo into `fixed_num_partitions/`, `naive_partition_keys/` and `utils/` (segment tree), splitting `fixed_num_partitions.py` into one class per file (`manager.py`, `partitions.py`, `partition.py`) and moving the logger from `__init__.py` to `fixed_num_partitions/log.py`.
  Only moved files and code around and updated import statements (`TYPE_CHECKING` type-hint imports to remove the circular import between `node.py` and `partition.py`), plus README layout/run notes; did not write any code logic.
