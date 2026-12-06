"""Tests for the variable-length sequence-order experiment."""

from experiments.synthetic.variable_length_order import (
    MAX_SEQUENCE_LENGTH,
    MIN_SEQUENCE_LENGTH,
    SequenceSplit,
    make_dataset,
)


def _sequences(split: SequenceSplit) -> list[tuple[int, ...]]:
    """Return each sequence without right-padding tokens."""
    return [
        tuple(row[: int(length)].tolist())
        for row, length in zip(split.tokens, split.lengths)
    ]


def test_dataset_pairs_reversals_with_opposite_labels() -> None:
    """Each split contains balanced reversal pairs of valid lengths."""
    train_split, test_split = make_dataset(20261211)

    for split in (train_split, test_split):
        sequences = _sequences(split)
        assert len(sequences) == len(set(sequences))
        assert split.labels.bincount().tolist() == [
            len(sequences) // 2,
            len(sequences) // 2,
        ]
        assert all(
            MIN_SEQUENCE_LENGTH <= len(sequence) <= MAX_SEQUENCE_LENGTH
            for sequence in sequences
        )
        assert all(sequence.count(1) == 1 for sequence in sequences)
        assert all(sequence.count(2) == 1 for sequence in sequences)
        assert all(
            token_id in (1, 2, 3, 4)
            for sequence in sequences
            for token_id in sequence
        )

        for index in range(0, len(sequences), 2):
            first = sequences[index]
            second = sequences[index + 1]
            assert second == tuple(reversed(first))
            assert split.labels[index] != split.labels[index + 1]
            assert sorted(first) == sorted(second)


def test_training_and_test_reversal_pairs_do_not_overlap() -> None:
    """The same sequence or its reversal cannot cross the data split."""
    train_split, test_split = make_dataset(20261212)
    train_sequences = set(_sequences(train_split))
    test_sequences = set(_sequences(test_split))

    assert train_sequences.isdisjoint(test_sequences)
    assert train_sequences.isdisjoint(
        {tuple(reversed(sequence)) for sequence in test_sequences}
    )
