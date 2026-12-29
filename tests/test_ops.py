from calc.ops import add, sub


def test_add():
    assert add(2, 3) == 5


def test_sub():
    assert sub(5, 3) == 2


def test_div():
    from calc.ops import div
    assert div(6, 3) == 2
