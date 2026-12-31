from emoji import demojize, emojize


def test_prefix_only_round_trip():
    delimiters = (":", "")
    label = demojize("😀", delimiters=delimiters)
    assert emojize(label, delimiters=delimiters) == "😀"
    assert emojize(":grinning_face:") == "😀"
