from member4_smart_agriculture.weather.weather import get_weather


def test_get_weather():
    assert get_weather("Nairobi")["location"] == "Nairobi"
