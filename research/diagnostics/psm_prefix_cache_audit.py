"""Audits the PSM binary-counter prefix-cache operation count.

This standalone diagnostic compares the printed occupied-root fold, a cached
fold ending at each occupied root, and a separately constructed static
Blelloch scan. It does not implement a KSKBL candidate, benchmark a device, or
reproduce the ICLR paper's experiments.

The audited algorithm is described in Yau et al., "Sequential Parallel
Duality in Prefix Scannable Models," ICLR 2026:
https://proceedings.iclr.cc/paper_files/paper/2026/file/
4fef2f009c960581664363987fbe34d5-Paper-Conference.pdf
"""

from __future__ import annotations

from dataclasses import dataclass

IDENTITY = object()


@dataclass
class AuditResult:
    """Operation counts from a finite symbolic prefix check.

    Attributes:
        chunks_checked: Number of input chunks processed.
        uncached_aggregation_calls: Calls made by carry merges and the
            printed per-prefix fold, including identity calls.
        cached_aggregation_calls: Calls made by carry merges and cache
            updates.
        root_levels_inspected: Root-array entries inspected while locating
            the nearest occupied higher level. The implementation uses a
            linear scan and counts its probes.
    """

    chunks_checked: int
    uncached_aggregation_calls: int = 0
    cached_aggregation_calls: int = 0
    root_levels_inspected: int = 0


def _aggregate(left: object, right: object) -> object:
    """Combines two symbolic values with a non-associative operation.

    The identity is removed from the expression tree so equality checks
    compare the actual parenthesization of non-identity operands.
    """
    if left is IDENTITY:
        return right
    if right is IDENTITY:
        return left
    return (left, right)


def _static_blelloch_prefixes(tokens: list[object]) -> list[object]:
    """Computes exclusive prefixes with a Blelloch tree.

    Pads non-power-of-two inputs with identity leaves.
    """
    tree_size = 1
    while tree_size < len(tokens):
        tree_size *= 2

    tree: list[object] = [IDENTITY] * (2 * tree_size)
    for token_index, token in enumerate(tokens):
        tree[tree_size + token_index] = token

    for node in range(tree_size - 1, 0, -1):
        tree[node] = _aggregate(tree[2 * node], tree[2 * node + 1])

    prefix_tree: list[object] = [IDENTITY] * (2 * tree_size)
    for node in range(1, tree_size):
        prefix_tree[2 * node] = prefix_tree[node]
        prefix_tree[2 * node + 1] = _aggregate(
            prefix_tree[node], tree[2 * node]
        )

    prefixes = [IDENTITY]
    for prefix_length in range(1, len(tokens) + 1):
        if prefix_length == tree_size:
            prefixes.append(tree[1])
        else:
            prefixes.append(prefix_tree[tree_size + prefix_length])
    return prefixes


def _insert_chunk(
    roots: list[object], prefix_cache: list[object], token_index: int
) -> tuple[object, int, int]:
    """Adds a chunk with the binary-counter carry operation."""
    carry: object = token_index
    level = 0
    merge_calls = 0

    while level < len(roots) and roots[level] is not IDENTITY:
        carry = _aggregate(roots[level], carry)
        merge_calls += 1
        roots[level] = IDENTITY
        prefix_cache[level] = IDENTITY
        level += 1

    while len(roots) <= level:
        roots.append(IDENTITY)
        prefix_cache.append(IDENTITY)
    roots[level] = carry
    return carry, level, merge_calls


def _cache_prefix(
    roots: list[object],
    prefix_cache: list[object],
    carry: object,
    level: int,
) -> tuple[int, int]:
    """Updates one cached fold and counts root-level inspections."""
    higher_level = level + 1
    inspections = 0
    while higher_level < len(roots):
        inspections += 1
        if roots[higher_level] is not IDENTITY:
            break
        higher_level += 1

    if higher_level < len(roots):
        prefix_cache[level] = _aggregate(prefix_cache[higher_level], carry)
        return 1, inspections

    prefix_cache[level] = carry
    return 0, inspections


def _fold_roots(roots: list[object]) -> tuple[object, int]:
    """Computes the printed MSB-to-LSB fold and counts its calls."""
    prefix: object = IDENTITY
    aggregation_calls = 0
    for level in range(len(roots) - 1, -1, -1):
        if roots[level] is not IDENTITY:
            prefix = _aggregate(prefix, roots[level])
            aggregation_calls += 1
    return prefix, aggregation_calls


def _verify_probe_formula(chunk_count: int, root_levels_inspected: int) -> None:
    """Checks the exact slot-probe sum for power-of-two stream lengths."""
    if chunk_count & (chunk_count - 1) != 0:
        return

    level_count = chunk_count.bit_length() - 1
    expected_inspections = sum(
        gap * ((1 << (level_count - gap)) - 1) for gap in range(1, level_count)
    )
    if root_levels_inspected != expected_inspections:
        raise AssertionError(
            "Root inspections disagree with the binary-gap count"
        )


def _advance_one_chunk(
    token_index: int,
    roots: list[object],
    prefix_cache: list[object],
    result: AuditResult,
) -> object:
    """Advances both online algorithms and checks this prefix."""
    carry, level, merge_calls = _insert_chunk(roots, prefix_cache, token_index)
    result.uncached_aggregation_calls += merge_calls
    result.cached_aggregation_calls += merge_calls

    prefix_calls, inspections = _cache_prefix(roots, prefix_cache, carry, level)
    result.cached_aggregation_calls += prefix_calls
    result.root_levels_inspected += inspections

    direct_prefix, direct_calls = _fold_roots(roots)
    result.uncached_aggregation_calls += direct_calls
    if direct_prefix != prefix_cache[level]:
        raise AssertionError(
            "Prefix cache changed parenthesization at chunk "
            f"{token_index + 1}"
        )

    _verify_probe_formula(token_index + 1, result.root_levels_inspected)
    return prefix_cache[level]


def audit_prefix_cache(chunk_count: int) -> AuditResult:
    """Checks cached prefixes against root folds and a static tree scan.

    Args:
        chunk_count: Positive number of symbolic chunks to process.

    Returns:
        Counts for the direct and cached aggregation procedures.

    Raises:
        ValueError: If `chunk_count` is less than one.
        AssertionError: If cached outputs disagree with the direct fold, the
            static Blelloch scan, or the probe-count formula.
    """
    if chunk_count < 1:
        raise ValueError("chunk_count must be positive")

    roots: list[object] = []
    prefix_cache: list[object] = []
    cached_outputs: list[object] = []
    result = AuditResult(chunks_checked=chunk_count)

    for token_index in range(chunk_count):
        cached_outputs.append(
            _advance_one_chunk(token_index, roots, prefix_cache, result)
        )

    static_outputs = _static_blelloch_prefixes(list(range(chunk_count)))[1:]
    if cached_outputs != static_outputs:
        raise AssertionError(
            "Online prefixes differ from the static Blelloch scan"
        )

    return result


def main() -> None:
    """Runs the finite audit and prints its scoped results."""
    result = audit_prefix_cache(512)
    print(f"Checked prefixes: {result.chunks_checked}")
    print(
        "Printed-procedure Agg calls: " f"{result.uncached_aggregation_calls}"
    )
    print(f"Cached-update Agg calls: {result.cached_aggregation_calls}")
    print(f"Root-level inspections: {result.root_levels_inspected}")


if __name__ == "__main__":
    main()
