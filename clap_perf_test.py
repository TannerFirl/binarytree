"""Benchmark harness for binarytree.Node.validate().

Builds a deeply skewed (single left-child chain) tree, which is the
pathological case described in the "Optimize Node.validate() to avoid
exponential blowup on skewed trees" commit: the pre-optimization
implementation padded every level with None placeholders, making
validate() run in O(2^height) time/memory. The optimized version only
visits real nodes, i.e. O(size).

Prints exactly one line: PERF_TIME_SEC=<float seconds>
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from binarytree import Node  # noqa: E402

# Depth of the skewed chain. Fixed/deterministic input, no randomness.
DEPTH = 22
# Number of times validate() is invoked (single call at this depth is
# already substantial under the old O(2^height) behavior, but we run
# multiple iterations for stable, measurable timing).
ITERATIONS = 3


def build_skewed_tree(depth: int) -> Node:
    root = Node(0)
    current = root
    for i in range(1, depth):
        current.left = Node(i)
        current = current.left
    return root


def main() -> None:
    root = build_skewed_tree(DEPTH)

    start = time.perf_counter()
    for _ in range(ITERATIONS):
        root.validate()
    end = time.perf_counter()

    elapsed = end - start
    print(f"PERF_TIME_SEC={elapsed}")


if __name__ == "__main__":
    main()
