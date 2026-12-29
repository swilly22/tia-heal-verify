from calc.strs import shout, whisper


def test_shout():
    assert shout("hi") == "HI!"


def test_whisper():
    assert whisper("HI") == "hi..."


def test_title():
    from calc.strs import title
    assert title("ab cd") == "Ab Cd"
