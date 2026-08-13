from models import InvalidTemperatureError, TemperatureSensor
from processor import SAMPLE_DATA, get_high_temperatures, read_sensor_data


def main():
    sensors = [
        TemperatureSensor(sensor_id=1, location="Nairobi"),
        TemperatureSensor(sensor_id=2, location="Mombasa"),
    ]

    valid_records = []
    for record in read_sensor_data(SAMPLE_DATA):
        sensor = sensors[(record["id"] - 1) % len(sensors)]
        try:
            sensor.record_temperature(record["temp"])
            valid_records.append(record)
            print(
                f"Sensor {sensor.sensor_id} at {sensor.location} recorded "
                f"{record['temp']} degrees."
            )
        except InvalidTemperatureError as exc:
            print(f"Warning: {exc}")

    print("High temperatures:", get_high_temperatures(valid_records))


if __name__ == "__main__":
    main()
