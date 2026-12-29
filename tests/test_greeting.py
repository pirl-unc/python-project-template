import pytest

from example_package import greeting


def test_greeting_preserves_internal_spaces():
    assert greeting("  Mary Jane  ") == "Hello, Mary Jane!"


def test_greeting_rejects_blank_names():
    with pytest.raises(ValueError, match="non-empty"):
        greeting("   ")
