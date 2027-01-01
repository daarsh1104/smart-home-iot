import json

TEMP_LIMIT = 30.0

def parse_reading(payload):
    try:
        data = json.loads(payload)
        temperature = float(data["temperature"])
        humidity = float(data["humidity"])
    except (ValueError, KeyError, TypeError):
        return None
    return {"temperature": temperature, "humidity": humidity,
            "alert": temperature > TEMP_LIMIT}