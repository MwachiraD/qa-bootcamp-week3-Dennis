from tests.pytest_basics import check_weather

def test_check_weather():
    assert check_weather(-5) == "It's freezing!"
    assert check_weather(10) == "It's cold."
    assert check_weather(25) == "It's warm."
    assert check_weather(35) == "It's hot."