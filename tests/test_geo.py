from calc.geo import rect, square


def test_square():
    assert square(3) == 9


def test_rect():
    assert rect(2, 4) == 8


def test_cube():
    from calc.geo import cube
    assert cube(2) == 8
