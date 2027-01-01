from logic import parse_reading

def test_normal_reading():
    result = parse_reading('{"temperature": 25, "humidity": 40}')
    assert result["alert"] is False

def test_high_temperature_alert():
    result = parse_reading('{"temperature": 35, "humidity": 40}')
    assert result["alert"] is True

def test_bad_data_is_ignored():
    assert parse_reading("hello") is None
