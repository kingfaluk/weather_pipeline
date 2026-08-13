SAMPLE_DATA = [
    {"id": 1, "temp": 22.5},
    {"id": 2, "temp": "error"},
    {"id": 3, "temp": 31.0},
]


def read_sensor_data(data_list):
    """Yield sensor records one at a time."""
    for record in data_list:
        yield record


def get_high_temperatures(data_list):
    """Return numeric temperature records above 30 degrees."""
    return [
        record
        for record in data_list
        if isinstance(record.get("temp"), (int, float))
        and not isinstance(record.get("temp"), bool)
        and record["temp"] > 30
    ]
