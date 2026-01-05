from slang.contextmanagers import namespace_containing

def test_namespace_containing():
    with namespace_containing(thing=42):
        assert thing == 42
    try:
        thing
    except NameError:
        pass
    else:
        raise AssertionError(
            f"Referencing undefined name outside of "
            f"context manager failed to raise NameError."
        )

