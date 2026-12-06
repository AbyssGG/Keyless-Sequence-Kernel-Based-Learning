"""Tests for the compositional associative-recall experiment."""

from experiments.synthetic.associative_recall import (
    KEY_IDS,
    QUERY_MARKER_ID,
    VALUE_IDS,
    SequenceSplit,
    make_dataset,
)


def _groups(split: SequenceSplit) -> list[list[tuple[int, ...]]]:
    """Return each consecutive four-example key-set group."""
    tokens = [tuple(row.tolist()) for row in split.tokens]
    return [tokens[index : index + 4] for index in range(0, len(tokens), 4)]


def test_groups_have_identical_bags_and_all_query_labels() -> None:
    """Each quartet is order-dependent and bag-of-token ambiguous."""
    train_split, _ = make_dataset(20261214)
    groups = _groups(train_split)

    for group_index, group in enumerate(groups):
        labels = train_split.labels[
            group_index * 4 : group_index * 4 + 4
        ].tolist()
        assert sorted(labels) == list(range(len(VALUE_IDS)))
        assert len({tuple(sorted(sequence)) for sequence in group}) == 1

        for sequence, label in zip(group, labels):
            key_value_pairs = dict(zip(sequence[0:8:2], sequence[1:8:2]))
            query_marker_position = sequence.index(QUERY_MARKER_ID)
            query_key = sequence[query_marker_position + 1]
            assert query_key in KEY_IDS
            assert key_value_pairs[query_key] - VALUE_IDS[0] == label


def test_key_sets_are_unique_disjoint_and_labels_are_balanced() -> None:
    """Training and test groups use disjoint four-key combinations."""
    train_split, test_split = make_dataset(20261215)

    assert len(train_split.key_sets) == len(set(train_split.key_sets))
    assert len(test_split.key_sets) == len(set(test_split.key_sets))
    assert set(train_split.key_sets).isdisjoint(test_split.key_sets)
    for split in (train_split, test_split):
        assert split.tokens.shape[1] == 10
        assert split.labels.bincount().tolist() == [
            split.labels.shape[0] // len(VALUE_IDS)
        ] * len(VALUE_IDS)
