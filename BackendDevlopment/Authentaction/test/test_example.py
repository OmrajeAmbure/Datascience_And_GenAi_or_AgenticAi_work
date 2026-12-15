def test_equal_or_not_equal():
    assert 1 + 2 == 3
    assert 3 != 1

def test_is_instance():
    assert isinstance(3, int)
    assert not isinstance(3, str)

def test_boolean():
    assert bool("Hello")
    assert not False

def test_validate_type():
    assert isinstance("Hello", str)
    assert isinstance(3.14, float)
    assert not isinstance(42, str)