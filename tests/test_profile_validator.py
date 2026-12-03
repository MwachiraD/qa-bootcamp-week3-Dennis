from profile_validator import is_notified
import pytest

def test_is_notified():
    assert is_notified({'settings': {'notifications': True}}) == True

def test_is_notified_missing_settings():
    assert is_notified({'username': 'John Doe'}) == False

def test_is_notified_empty_settings():
    assert is_notified({'settings': {}}) == False

def test_is_notified_invalid_settings():
    assert is_notified({'settings': "notifications enabled"}) == False
    

@pytest.mark.parametrize("user, expected", [
    ({'settings': {'notifications': True}}, True),
    ({'username': 'John Doe'}, False),
    ({'settings': {}}, False),
    ({'settings': "notifications enabled"}, False),
    ({'settings': None}, False),
    ({'settings': {'notifications': False}}, False),
])
def test_is_notified_parametrized(user, expected):
    assert is_notified(user) == expected