def add(a, b):
    return a + b


def test_add():

    assert add(10, 20) == 30

    assert add(5, 5) == 10

    assert add(0, 0) == 0