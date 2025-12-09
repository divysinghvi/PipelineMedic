"""Sample test to verify testing infrastructure."""

import pytest


def test_sample():
    """Sample test that always passes."""
    assert True


def test_addition():
    """Test basic addition."""
    assert 1 + 1 == 2


def test_string_concatenation():
    """Test string concatenation."""
    assert "hello" + " " + "world" == "hello world"
